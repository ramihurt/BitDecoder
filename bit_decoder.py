from global_can_specs import *
from loggerv2 import log

def extract_bits(data_bytes, byte_num, bit_pos, bit_len):
    """
    Extract bits from data_bytes.

    Parameters:
    - data_bytes: bytes or bytearray, indexed from 0
    - byte_num: 1-based byte index
    - bit_pos: 0-based bit position within the byte (0 = LSB)
    - bit_len: number of bits to extract

    Returns:
    - Integer value of extracted bits
    """
    byte_index = byte_num - 1
    if byte_index >= len(data_bytes):
        raise IndexError(f"Byte number {byte_num} out of range for data length {len(data_bytes)}")

    byte_val = data_bytes[byte_index]

    # Shift right to remove lower bits before bit_pos
    shifted = byte_val >> bit_pos

    # Mask to get only bit_len bits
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