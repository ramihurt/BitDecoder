from global_can_specs import *
from loggerv2 import log

def extract_bits(data_bytes, byte_num, bit_pos, bit_len):
    """
    Extract bits from data_bytes, supports multi-byte fields.
    :param data_bytes: bytes or bytearray, indexed from 0
    :param byte_num: 1-based byte index where the field starts (lowest byte number)
    :param bit_pos: 0-based bit position within the starting byte (0 = LSB)
    :param bit_len: number of bits to extract
    :return: Integer value of extracted bits
    """
    # Calculate how many bytes are needed to cover bit_len starting at bit_pos
    log(f"data bytes: {data_bytes}", "DEBUG")
    num_bytes = (bit_len + 7) // 8 # Ceiling division to cover all bits
    log(f"Extracting {num_bytes} byte(s)", "DEBUG")

    # Calculate start and end byte indices (0-based)
    start_byte_index = byte_num
    end_byte_index = start_byte_index - num_bytes
    log(f"Start byte index: {start_byte_index} and end byte index: {end_byte_index}", "DEBUG")

    if (end_byte_index > len(data_bytes)):
        raise IndexError(f"Bytes {start_byte_index} to {end_byte_index} is out of range")

    # Extract relevant bytes and combine into an integer (big endian)
    # Since bit_pos is LSB=0 in the starting byte, and bytes are ordered from low to high, we combine the
    # bytes with the lowest byte first.
    extracted_bytes = data_bytes[end_byte_index:start_byte_index]

    combined = 0
    for b in extracted_bytes:
        combined = (combined << 8) | b

    # Shift right by bit_pos to remove the lower bits before the field
    shifted = combined >> bit_pos

    mask = (1 << bit_len) - 1

    return shifted & mask

def hex_to_bits(hex_string):
    # Extract CAN ID (first 3 hex digits)
    can_id = hex_string[:3]
    # Extract data payload after CAN ID
    data_hex = hex_string[3:]

    log(f"CAN ID: {can_id}", "INFO")
    log(f"Data hex: '{data_hex}' (length {len(data_hex)})", "DEBUG")

    # Validate data length is even (full bytes)
    if len(data_hex) % 2 != 0:
        raise ValueError("Data payload length must be an even number of hex digits.")

    data_bytes = bytes.fromhex(data_hex)
    log(f"Data length: {len(data_bytes)} bytes", "INFO")

    # Lookup fields dictionary for this CAN ID
    fields = FIELDS_MAP.get(can_id)
    if not fields:
        log(f"No field definitions found for CAN ID {can_id}.", "ERROR")
        return

    # Extract and print each field value
    for field_name, (byte_num, bit_pos, bit_len) in fields.items():
        try:
            value = extract_bits(data_bytes, byte_num, bit_pos, bit_len)
            log(f"{field_name}: {value} (0x{value:X})", "INFO")
        except IndexError as e:
            log(f"{field_name}: Error - {e}", "ERROR")


while True:
    can_frame = input("Enter a can frame or 'q' to quit: ").strip()
    if can_frame in ("q", "quit"):
        print("Exiting. Goodbye!")
        break
    hex_to_bits(can_frame)