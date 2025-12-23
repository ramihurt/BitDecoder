# Define fields with (byte_number, bit_position, bit_length)
# byte_number: 1-based index of the byte in the data
# bit_position: 0-based bit index within the byte (0 = least significant bit)
# bit_length: number of bits to extract

FIELDS_021 = {
    "DLMTL_FYZW": (4, 5, 1),
    "WWPYM_CZUUC": (4, 7, 1),
}

FIELDS_027 = {
    "BPLTK": (5, 6, 1),
    "CVV": (4, 5, 2),
    "GHT99": (4, 7, 1),
}

FIELDS_077 = {
    "BMYB": (5, 7, 1),
    "BUWZV": (5, 6, 1),
    "HZP_JQFC91": (2, 0, 10),
    "KKM": (4, 0, 10),
    "LKEDG": (1, 6, 1),
    "MVWR_XXKL35": (6, 0, 10),
    "QZVL_OEY66": (3, 6, 1),
    "UVHE_NZHEZ": (3, 7, 1),
    "XJW_YQPX": (1, 7, 1),
}

FIELDS_093 = {
    "AZR": (8, 0, 8),
    "LZZUM_JCB": (1, 0, 6),
    "MOUGR": (1, 7, 1),
    "XXEQR_GCQR43": (3, 0, 16),
}

FIELDS_0A4 = {
    "XVG_XGHX33": (1, 7, 1),
}

FIELDS_0B9 = {
    "PVE": (1, 7, 1),
    "UNQNL": (1, 0, 1),
}

FIELDS_0C0 = {
    "FIF": (7, 0, 6),
    "GSFU_AHBE": (4, 3, 1),
    "HNZKX86": (4, 6, 1),
    "SUAXX_JCGOT": (8, 0, 8),
    "UQB": (7, 6, 2),
}

FIELDS_0C8 = {
    "QAVH_VFYQE": (2, 0, 16),
}

FIELDS_0CF = {
    "HYP_CIL85": (2, 0, 8),
    "KDWQU": (3, 7, 1),
    "SVEXX": (1, 0, 8),
    "ZLMPO": (2, 0, 8),
}

FIELDS_0E3 = {
    "GDP4": (3, 6, 1),
    "PQTWS_BLHT": (3, 4, 2),
}

FIELDS_102 = {
    "CGJF": (6, 1, 1),
}

FIELDS_125 = {
    "ZRZAM": (1, 1, 7),
}

FIELDS_12D = {
    "BYH51": (10, 0, 8),
    "CZK_BOB73": (13, 4, 12),
    "MPAMV_FLGF57": (14, 2, 10),
    "TTT37": (16, 0, 16),
    "UUCSS_CACG": (11, 0, 8),
}

FIELDS_134 = {
    "AVP_DMOQV": (8, 0, 9),
    "DKFA": (24, 1, 7),
    "DWVG64": (25, 4, 2),
    "FCLGK51": (10, 0, 9),
    "FYRA": (5, 0, 1),
    "HHHUJ": (23, 0, 1),
    "IBJS": (28, 0, 7),
    "IPP17": (13, 1, 7),
    "JVP_QIRK": (17, 1, 7),
    "KPD58": (7, 2, 2),
    "MLPVT_PQIE": (12, 0, 9),
    "MMW": (9, 1, 7),
    "MTV38": (15, 1, 7),
    "NDM": (18, 0, 9),
    "NXP91": (11, 1, 7),
    "OBBF_VYJWF": (19, 1, 7),
    "OHRNJ_GCZP": (7, 1, 1),
    "QHN_YKD": (7, 5, 3),
    "QWP75": (6, 5, 3),
    "RVRSP_RFQB63": (21, 1, 7),
    "SAYUK_DNLL": (23, 1, 7),
    "SCDSY27": (3, 7, 1),
    "TJL_GPUZ68": (25, 3, 1),
    "VDFL": (6, 0, 2),
    "VLYJK_ASB46": (22, 0, 9),
    "VNSQ": (24, 0, 1),
    "VYQ": (16, 0, 9),
    "WMPY86": (20, 0, 9),
    "WPS_KMS73": (25, 6, 2),
    "XBC": (14, 0, 9),
    "XCWSD": (29, 0, 7),
    "YLWJ": (7, 4, 1),
}

FIELDS_15C = {
    "ECKW_NEIDK16": (3, 1, 1),
    "IFWO": (4, 2, 2),
    "OLW_POPDX": (6, 0, 1),
    "PYERV_ZOBGE23": (4, 5, 1),
    "VLER_SFI63": (2, 0, 8),
    "VZTWX_AIQ": (1, 0, 8),
    "XLNJ_TYIQ21": (4, 6, 2),
}

FIELDS_172 = {
    "BQK_VHUV": (2, 0, 2),
    "OVX_ILISC": (6, 1, 13),
    "QNJ_BRCBQ54": (4, 0, 13),
    "UUQCJ_NCZP16": (2, 2, 13),
    "XVO23": (8, 2, 13),
}

FIELDS_1A1 = {
    "CNW_KSXO": (2, 0, 2),
    "DNRAA_DAFU": (4, 0, 13),
    "EEA_DAW": (8, 2, 13),
    "XTXPJ_TLWVW": (6, 1, 13),
    "ZIKZF_FCX": (2, 2, 13),
}

FIELDS_1CA = {
    "YELMH_XJEOQ": (11, 0, 9),
}

FIELDS_1F5 = {
    "BXPZA10": (2, 5, 3),
    "HIZEL_WLJA": (22, 0, 18),
    "JCNLV_CMXEH94": (2, 0, 2),
    "MJUWL_DRHOM50": (30, 0, 17),
    "NISB_RLWD54": (19, 0, 16),
    "NKCU_NIJ": (1, 2, 1),
    "PRNN_BGFIE35": (1, 0, 1),
    "SZQ_NGLZ38": (1, 7, 1),
    "TDY": (15, 0, 17),
    "THMHD_GAH": (1, 1, 1),
    "UWQ": (1, 5, 1),
    "VRKG_MITQ": (1, 6, 1),
    "VSYQI": (6, 0, 14),
    "VXO_URZT": (1, 4, 1),
    "VZBWZ": (25, 0, 18),
    "XMZXX_NGE27": (17, 0, 16),
    "XUBQG_OEHE": (1, 3, 1),
}

FIELDS_227 = {
    "AJI_TOH87": (20, 0, 16),
    "APE_WMVG": (22, 0, 16),
    "ARU": (15, 1, 7),
    "CYHJ_FOU98": (8, 0, 64),
    "FVSK": (13, 1, 3),
    "GUJK": (11, 0, 3),
    "HQW": (12, 0, 8),
    "ICY_PXNK": (10, 0, 16),
    "LFS91": (18, 7, 2),
    "MTN": (17, 1, 7),
    "NGT_JXV23": (18, 2, 2),
    "NLF48": (14, 0, 9),
    "OGI": (16, 0, 9),
    "TICDR_BKH": (24, 0, 10),
    "VNZKO": (13, 4, 4),
    "VPDH_GGZIJ": (18, 4, 3),
    "WAYB_UFUOZ": (11, 3, 3),
    "WIQ53": (11, 7, 1),
}

FIELDS_241 = {
    "CXVEA_WKBC22": (2, 0, 10),
    "NDGRW": (2, 0, 10),
    "RAUCG": (1, 2, 2),
    "ZQOPB_UGKQ12": (1, 4, 4),
}

FIELDS_268 = {
    "ITG_DMG": (2, 7, 9),
    "KDYNB": (2, 0, 3),
}

FIELDS_28B = {
    "RIR": (6, 0, 22),
}

FIELDS_29B = {
    "HCQ_IGEFF91": (8, 0, 8),
    "QML_PZPT17": (5, 0, 4),
    "RSFMU_LSUC": (5, 4, 4),
}

FIELDS_2F2 = {
    "BGDB_QSBPD": (5, 0, 8),
    "DHEWE": (3, 0, 8),
    "GEC_WYZD99": (4, 0, 8),
    "GSGFV11": (7, 0, 8),
    "ISLLF": (8, 0, 8),
    "JVA": (6, 0, 8),
}

FIELDS_308 = {
    "BVJZX": (4, 0, 1),
    "BWT_JXZSI60": (3, 0, 1),
    "URZSJ": (1, 0, 1),
    "YAPOQ_SXKN37": (2, 0, 1),
}

FIELDS_32D = {
    "FYW39": (3, 0, 2),
    "KSV": (3, 2, 2),
    "QWM_ZQTFM": (3, 4, 2),
    "SWGO41": (2, 2, 2),
    "UOCX": (2, 6, 2),
    "WREMN3": (2, 4, 2),
    "XDCDW": (3, 6, 2),
    "YOJUF_EGA": (4, 6, 2),
}

FIELDS_33D = {
    "AAVGM_DKLTI33": (3, 0, 8),
    "BQLMV_ODW": (2, 0, 8),
    "EZX_PZA63": (7, 0, 8),
    "FSES_HDXIZ55": (6, 0, 8),
    "FYQI_HYSE54": (1, 0, 8),
    "PTKL54": (4, 0, 8),
    "QRXKZ": (8, 0, 8),
    "WYLL": (5, 0, 8),
}

FIELDS_348 = {
    "ANDL_TGSSU": (3, 0, 8),
    "FFAE_HVIXW": (8, 0, 8),
    "ITUMI_YLXS": (7, 0, 8),
    "LKVQ": (4, 0, 8),
    "MTJ_UEFU": (5, 0, 8),
    "SBMDW_BGI": (1, 0, 8),
    "UTSM_CFK40": (6, 0, 8),
    "XKIL71": (2, 0, 8),
}

FIELDS_376 = {
    "HXJ_UEEQ": (4, 0, 8),
    "IEJA_QYE60": (8, 0, 8),
    "IROEW_FSTOU": (6, 0, 8),
    "ITE49": (3, 0, 8),
    "MDD60": (1, 0, 8),
    "UURJL_RHZC": (7, 0, 8),
    "VLK": (5, 0, 8),
    "YMQ": (2, 0, 8),
}

FIELDS_385 = {
    "CEA": (7, 0, 8),
    "DJI56": (6, 0, 8),
    "HICN_HQYZT": (3, 0, 8),
    "HZARL_NRN20": (2, 0, 8),
    "JZZP_OWZB96": (8, 0, 8),
    "OIWTP_KAE68": (5, 0, 8),
    "PYPJA": (1, 0, 8),
    "UXRZ_NGCF14": (4, 0, 8),
}

FIELDS_3D7 = {
    "BVGD55": (7, 0, 8),
    "FZI_DMZHA": (8, 0, 8),
    "IMA98": (2, 0, 8),
    "IYM60": (1, 0, 8),
    "MVJK93": (5, 0, 8),
    "RQDIP": (6, 0, 8),
    "XYDQ": (4, 0, 8),
    "YOHX": (3, 0, 8),
}

FIELDS_401 = {
    "OVSQ63": (1, 7, 1),
}

FIELDS_419 = {
    "CEIA_MURF": (3, 0, 8),
    "EYDQ_EGXBO66": (8, 0, 8),
    "KPX": (7, 0, 8),
    "LOJ_QJF4": (5, 0, 8),
    "OQA": (6, 0, 8),
    "TDZ_WKWB11": (4, 0, 8),
    "XBQJ_XVKRR73": (2, 0, 8),
    "ZBUE_EUOR": (1, 0, 8),
}

FIELDS_44F = {
    "DIEFI_ATR": (4, 0, 8),
    "HFCJT_ROBE86": (6, 0, 8),
    "JBV": (1, 0, 8),
    "LRKIE": (5, 0, 8),
    "MBC": (7, 0, 8),
    "OBDQ": (2, 0, 8),
    "SYJ_GKGGJ40": (3, 0, 8),
    "TSUWW": (8, 0, 8),
}

FIELDS_462 = {
    "FPMCK88": (7, 0, 8),
    "HHET_LMFW": (3, 0, 8),
    "KGWY_ZRCYY": (1, 0, 8),
    "OPAC_DLPO": (4, 0, 8),
    "ROMS": (6, 0, 8),
    "SZKR_HFVVC": (8, 0, 8),
    "TSEQ_MWZ71": (5, 0, 8),
    "ZWO39": (2, 0, 8),
}

FIELDS_46D = {
    "DVTYM82": (2, 0, 8),
    "GES": (3, 0, 8),
    "NWS40": (8, 0, 8),
    "SAT_MEJBL": (6, 0, 8),
    "SOGGV_JSZV55": (5, 0, 8),
    "STO_RDOF51": (1, 0, 8),
    "VEO": (4, 0, 8),
    "WRL36": (7, 0, 8),
}

FIELDS_47C = {
    "JVE_ACU92": (2, 0, 8),
    "LDSPW_EXX": (7, 0, 8),
    "MNRG_FPEGR46": (1, 0, 8),
    "NECEU_OZWT": (3, 0, 8),
    "QCQT_HPU": (8, 0, 8),
    "QINRS4": (6, 0, 8),
    "QNRO28": (4, 0, 8),
    "TASP": (5, 0, 8),
}

FIELDS_483 = {
    "FEB": (8, 0, 32),
    "NOCT_AHRIT": (4, 6, 2),
    "OPP_ZATPH84": (2, 0, 16),
}

FIELDS_484 = {
    "DFO": (3, 0, 8),
    "JIK": (1, 0, 8),
    "KEC": (6, 0, 8),
    "ODZ": (8, 0, 8),
    "QBVJ_FAMO": (7, 0, 8),
    "RLY_OJO15": (4, 0, 8),
    "XKKOI_CGE": (2, 0, 8),
    "ZVJ": (5, 0, 8),
}

FIELDS_4B2 = {
    "GKK": (8, 0, 8),
    "GZTNN44": (5, 0, 8),
    "QNQG_GTBDS": (1, 0, 8),
    "QRKY_DVK92": (7, 0, 8),
    "TKIQ_TLETS": (3, 0, 8),
    "UGW8": (6, 0, 8),
    "XWTZ": (2, 0, 8),
    "ZFTH_JGADA": (4, 0, 8),
}

FIELDS_4EA = {
    "CIWSU_POQ63": (1, 0, 1),
    "LEX_XDYA54": (1, 2, 3),
}

FIELDS_4F2 = {
    "BAS": (2, 0, 10),
    "FHT": (4, 0, 13),
    "FVZ": (5, 4, 4),
    "GXS_KLEV": (7, 1, 7),
    "GXXX52": (3, 7, 1),
    "MZZRJ": (1, 4, 4),
    "OURCJ": (6, 0, 12),
    "TCGK": (7, 0, 1),
    "VZXU1": (1, 2, 2),
}

FIELDS_4F7 = {
    "DJVV_PQVJB76": (1, 2, 1),
    "FTE_CFYUP": (8, 0, 24),
    "GJG": (1, 0, 2),
    "KDAP_NFEMR": (2, 6, 2),
    "KYF_QUD": (4, 0, 10),
    "LCNDH_SMQC39": (3, 2, 10),
    "LXUE18": (5, 0, 8),
    "MXB_AOCK": (2, 5, 1),
    "UNJDM_KFZ": (2, 4, 1),
    "VNPT_NIGY": (1, 3, 1),
    "YTB": (1, 4, 4),
}

FIELDS_50A = {
    "ODZ": (8, 0, 24),
    "SBLQ_JOO47": (2, 0, 12),
    "SUUTK_KEOCP": (1, 4, 4),
    "UCT_QMOSR": (4, 0, 16),
    "ZSUG60": (5, 0, 8),
}

FIELDS_529 = {
    "ALKEM": (3, 0, 8),
    "AWE": (8, 4, 1),
    "BZM": (5, 4, 2),
    "LQQZ": (8, 0, 4),
    "OTT_JVX": (7, 2, 2),
    "RKM": (5, 0, 2),
    "RVFY_YCAS33": (4, 6, 2),
    "WMCU_RTEIC65": (5, 2, 2),
    "WNXH11": (4, 3, 1),
}

FIELDS_539 = {
    "BCLL_PQQD": (3, 4, 2),
    "DBK": (5, 0, 2),
    "DFI_WEP26": (3, 0, 2),
    "EAXR_KUWJP": (7, 3, 3),
    "ELJ_FTFW": (5, 4, 2),
    "JDAMP": (6, 0, 3),
    "JSEZ_FZIH": (5, 6, 2),
    "LFGR_BVKLE69": (6, 3, 3),
    "NVRE": (4, 7, 1),
    "SKUU_PSVW": (4, 0, 2),
    "TLZV_ZCGOC22": (3, 2, 2),
    "VRD51": (8, 0, 3),
    "WWV": (5, 2, 2),
    "WYGEK14": (2, 0, 16),
    "XOKWD": (7, 0, 3),
    "XUAJ_CAZ66": (4, 4, 3),
    "YSWGY_YHKLI": (3, 6, 2),
}

FIELDS_575 = {
    "GQV_SUF": (8, 0, 16),
    "IQBXC": (4, 0, 16),
    "QDD": (6, 0, 16),
    "RXNL": (2, 0, 13),
    "UPC": (1, 5, 3),
}

FIELDS_58D = {
    "CQUFB_WOO": (1, 4, 4),
    "IXVT_KCS": (5, 0, 6),
    "LJMN": (2, 0, 12),
    "UKCKD": (4, 0, 16),
    "UWVM_TWC48": (8, 0, 24),
}

FIELDS_5BB = {
    "JDS39": (1, 6, 2),
    "UKANP46": (2, 4, 1),
    "WGCS_UHDWY87": (2, 6, 8),
    "ZBLRN": (2, 5, 1),
}

FIELDS_5D2 = {
    "OIL_ODY": (7, 5, 3),
    "SWLWT": (8, 0, 2),
}

FIELDS_5DA = {
    "BVS": (2, 0, 16),
}

FIELDS_5DF = {
    "CBDN_FVJ": (2, 0, 16),
    "MCYN_CJPED": (6, 0, 16),
    "XSLB38": (4, 0, 16),
}

FIELDS_5E1 = {
    "ENFXQ_ITZRY": (1, 0, 8),
}

FIELDS_5E4 = {
    "CEISH": (9, 4, 1),
    "IPW_TGAGU35": (9, 6, 1),
    "RGV_SVVTS75": (9, 5, 1),
    "SIKHC_OHYO": (2, 0, 8),
    "WLGCT_JZWHH": (9, 7, 1),
}

FIELDS_5E9 = {
    "APKF_GLZI76": (3, 0, 8),
}

FIELDS_5FE = {
    "AQGCH_NPRYH": (4, 0, 8),
}

FIELDS_621 = {
    "GKCS": (22, 4, 1),
    "INR": (22, 5, 2),
    "NIDV_OPLQY92": (22, 7, 8),
    "UVUB": (21, 7, 8),
    "VAW_RTIVR": (12, 7, 1),
    "ZACJ_MWH74": (5, 0, 8),
}

FIELDS_64B = {
    "RQLN_RKLWO32": (6, 0, 8),
}

FIELDS_669 = {
    "BZO78": (10, 0, 2),
    "DVB_BJMMD": (11, 4, 2),
    "GDDAT_CSZGS65": (14, 2, 1),
    "HDPH_BKQZ9": (10, 6, 2),
    "NCHGF8": (9, 6, 2),
    "PNZ80": (9, 2, 2),
    "TZV_AOMOZ": (12, 4, 2),
    "UOS_CBB88": (10, 2, 2),
    "UVZA": (12, 0, 2),
}

FIELDS_670 = {
    "GVPW": (15, 7, 1),
    "HAUH": (16, 2, 1),
    "LAQS_VEBHQ": (14, 1, 2),
    "LGGU": (14, 0, 1),
    "NQUYL_SRYE39": (14, 3, 2),
    "WKSSK_JNKFD": (16, 3, 1),
}

FIELDS_673 = {
    "CZPZV": (7, 2, 8),
    "GJOH47": (2, 0, 8),
    "HBYTS_RJZ31": (5, 2, 8),
    "MYUYQ66": (8, 4, 6),
    "RMW76": (4, 2, 6),
    "VEM": (1, 0, 8),
    "XGK68": (7, 0, 8),
    "ZIEQS": (6, 2, 8),
    "ZTNWC16": (3, 0, 8),
}

FIELDS_681 = {
    "GXP75": (8, 0, 8),
}

FIELDS_682 = {
    "GJH_FJAW": (16, 0, 64),
}

FIELDS_68F = {
    "BRJ_EUYPD": (24, 0, 64),
}

FIELDS_6A6 = {
    "HGO": (1, 0, 8),
    "JNM_FLIRC10": (7, 0, 1),
    "POKF_IPD": (32, 0, 64),
    "QLHS_OQT57": (7, 1, 1),
}

FIELDS_6D7 = {
    "VSGSA_YSFNC63": (2, 2, 6),
}

FIELDS_6DC = {
    "HEE_JZD": (4, 0, 16),
    "JFGK": (2, 0, 12),
    "KYTET20": (6, 4, 10),
    "VWX_QCUVN": (1, 4, 4),
    "VXHO_JYXZO30": (8, 0, 10),
    "YTZFX": (7, 2, 10),
}

FIELDS_6E4 = {
    "IBK_RNCP81": (2, 0, 8),
    "IRS": (3, 0, 8),
    "MDBG_YTS65": (1, 0, 8),
    "QGZEL": (5, 0, 4),
    "RNR": (6, 0, 4),
    "TJUF61": (7, 0, 5),
    "UZEJS": (4, 0, 8),
}

FIELDS_706 = {
    "ACL_CTTZK": (5, 7, 1),
    "AMKT42": (6, 1, 1),
    "AQX_RJAQ": (2, 5, 1),
    "AUIZ_PHLR": (3, 0, 4),
    "DDQ_HGT": (2, 4, 1),
    "DQBHG_SPIBC": (2, 0, 1),
    "EAIRS": (1, 3, 1),
    "ECFN_NJPZ32": (6, 7, 1),
    "EGKH_SHPR": (1, 2, 1),
    "IEM": (4, 4, 3),
    "JFS_SMV": (3, 6, 1),
    "KJXW": (7, 6, 2),
    "KTY": (3, 4, 1),
    "MIZM72": (7, 0, 6),
    "MKLDC39": (4, 3, 1),
    "NMYC": (5, 6, 1),
    "NUTE_KTWG": (6, 0, 1),
    "PODZX_YKGL5": (1, 4, 1),
    "QFVMF38": (5, 5, 1),
    "RKY_MORU33": (1, 6, 1),
    "RUB_BCVBY17": (1, 0, 1),
    "SVBFK_GSE": (3, 7, 1),
    "TUV_PVPAA": (2, 6, 1),
    "UAW_CPN": (2, 1, 1),
    "UPTTG": (6, 3, 1),
    "UYBCM70": (2, 2, 1),
    "VSV_CYTJ": (4, 7, 1),
    "WEA58": (2, 7, 1),
    "YIDE_FNO": (4, 0, 3),
    "YPHWT": (1, 7, 1),
    "YPXU_POFXZ17": (1, 1, 1),
    "YXEZ_XCQXL55": (3, 5, 1),
    "ZMCL_OSHW87": (2, 3, 1),
}

FIELDS_71A = {
    "RFVYR93": (1, 0, 8),
}

FIELDS_721 = {
    "APDJ": (8, 4, 2),
    "DADI_QXQ": (7, 2, 1),
    "GOZJW_ZZN": (3, 0, 1),
    "JHIVE": (4, 1, 1),
    "LMOY": (7, 0, 2),
    "OTP_MRQWN": (4, 6, 2),
    "TBSUV": (5, 2, 6),
    "ZRTUC_YHV": (4, 3, 3),
}

FIELDS_72A = {
    "CHOL": (3, 0, 8),
    "DWQDJ_YFI": (2, 0, 8),
    "GLVS_OYJY67": (1, 4, 4),
    "GZT_IBU": (1, 0, 4),
}

FIELDS_73C = {
    "ATPAA": (5, 0, 8),
    "CMWD": (2, 0, 8),
    "GTQZ_VKUI": (3, 0, 8),
    "HVKK_OTK88": (4, 0, 8),
    "IVMLU_SQJ94": (1, 0, 8),
}

FIELDS_73E = {
    "BIUE": (1, 0, 1),
    "ESUI_NMOCU": (3, 4, 2),
    "EWK": (3, 6, 8),
    "EZGGZ44": (1, 3, 1),
    "QXIW": (3, 3, 1),
    "RFKWJ_SIQV": (1, 1, 1),
}

FIELDS_740 = {
    "KWL_WPWPP51": (4, 0, 8),
}

FIELDS_755 = {
    "NPXT_FHEZ16": (1, 4, 4),
}

FIELDS_76E = {
    "GKJA24": (6, 0, 2),
    "GZY": (2, 0, 1),
    "IMV": (2, 2, 2),
}

FIELDS_774 = {
    "DLLOT_VWZ78": (6, 4, 2),
    "DZRFL58": (5, 6, 2),
    "EKDHJ47": (6, 2, 2),
    "HQFRF54": (4, 6, 2),
    "IYW": (4, 0, 2),
    "MNTES23": (6, 0, 2),
    "TGOSN90": (4, 2, 2),
    "VPQU49": (6, 6, 2),
    "ZMU_FUV": (4, 4, 2),
}

FIELDS_78A = {
    "OKZCK_NYW": (23, 1, 1),
    "SYUA_UQYE": (5, 2, 2),
    "XXG": (5, 1, 1),
}

FIELDS_78D = {
    "AJS_DKJOU": (3, 6, 2),
    "FAXKZ_SVYG81": (4, 0, 8),
    "MHOY42": (6, 0, 4),
    "MZP95": (2, 0, 4),
    "QKCM_DFEPK": (5, 0, 8),
    "QOI_ZDK58": (3, 2, 2),
    "RFN": (1, 0, 8),
    "UGYJ_JUBY73": (2, 6, 2),
    "VQWY15": (8, 0, 8),
    "XSAIU_WHBV39": (7, 0, 8),
    "XXBFN": (2, 4, 2),
}

FIELDS_792 = {
    "BJNF": (2, 0, 4),
    "CBNLW7": (2, 4, 2),
    "JOV": (3, 2, 2),
    "MHHOL_IGX": (3, 0, 2),
    "MOMM_VVR44": (3, 6, 2),
    "NTYAH12": (7, 0, 8),
    "RMQ28": (3, 4, 2),
    "SBRO_ZJXAM0": (2, 6, 2),
    "SDB_QGSRE66": (1, 2, 2),
    "THHE_EOXT89": (1, 6, 2),
    "TVWB5": (8, 0, 8),
    "VGW_PCQOZ16": (1, 0, 2),
    "ZVGYH_YTZCQ": (1, 4, 2),
}

FIELDS_7A1 = {
    "EJMF_PHHJW59": (2, 0, 8),
    "HRGY_EQJ93": (1, 6, 2),
    "NNRQE32": (7, 0, 8),
    "RSX_UVN": (1, 2, 2),
    "TYVKH_EVQH": (1, 4, 2),
    "UCOL92": (8, 0, 8),
    "UVMZ": (1, 0, 2),
}

FIELDS_7B9 = {
    "CJBZ_DAKUD": (6, 1, 1),
    "PLPDO": (6, 2, 2),
    "XEL58": (2, 0, 8),
}

FIELDS_7F2 = {
    "EYLQ_DKHOD31": (8, 0, 8),
    "OGKT_KWK": (4, 0, 2),
    "URJU": (3, 0, 2),
    "ZZV_JOCW56": (4, 2, 2),
}

FIELDS_803 = {
    "GIXUC": (7, 2, 3),
    "UASSM": (7, 1, 1),
    "UTC": (7, 5, 3),
    "VJWSE_SLZKN40": (3, 0, 3),
    "VXK_OOLY70": (6, 2, 3),
    "WXU": (6, 5, 3),
}

FIELDS_812 = {
    "BAXIG_YOHUW": (1, 7, 1),
    "BNIR20": (1, 5, 1),
    "CZQFN": (1, 2, 1),
    "IRXJ66": (2, 6, 1),
    "KOW_BEK": (1, 4, 1),
    "LHG_KKLJG": (1, 1, 1),
    "RXTGY_GJOFV22": (1, 6, 1),
    "VKM": (2, 7, 1),
    "YUADV_OHUT": (1, 0, 1),
    "ZSRL_ZWK": (1, 3, 1),
}

FIELDS_813 = {
    "GHPXY_ZXMG": (7, 0, 8),
}

FIELDS_846 = {
    "MGNGP36": (8, 0, 32),
    "PKSA_CXOUV": (4, 0, 32),
}

FIELDS_853 = {
    "EIPY10": (2, 0, 16),
    "ZPZ_LSZX": (2, 0, 16),
}

FIELDS_85E = {
    "RPBC_MENG": (8, 3, 4),
}

FIELDS_878 = {
    "ANA44": (41, 0, 64),
    "AYVM": (43, 0, 16),
    "FIYD": (1, 0, 8),
    "GQH_PBEW5": (51, 0, 64),
    "HZQ": (23, 0, 16),
    "KHN_KICSL86": (21, 0, 64),
    "MCSSB": (61, 0, 64),
    "NWLOX12": (53, 0, 16),
    "OJY_KCRO25": (31, 0, 64),
    "PLM": (11, 0, 64),
    "RZW": (13, 0, 16),
    "XQA1": (3, 0, 16),
    "ZJXTH_LSPY": (33, 0, 16),
}

FIELDS_8A3 = {
    "BKXP": (43, 0, 16),
    "BOCKI_DYMQ": (1, 0, 8),
    "FJRAR": (13, 0, 16),
    "IAJXJ_SVPEO": (33, 0, 16),
    "IYZ": (31, 0, 64),
    "JQWIN_PHOR24": (23, 0, 16),
    "ODU": (21, 0, 64),
    "OYBGI_EJOWP80": (11, 0, 64),
    "QOA_ENUEC": (53, 0, 16),
    "RONBG": (3, 0, 16),
    "RYRM_KGWH": (41, 0, 64),
    "TWMU_KVR40": (61, 0, 64),
    "VZUE_BEQS12": (51, 0, 64),
}

FIELDS_8EB = {
    "AUXTC": (1, 0, 3),
    "CJYOM_VAPF": (3, 1, 2),
    "CLQDJ": (3, 3, 3),
    "CSHIN_OUMN49": (1, 3, 5),
}

FIELDS_8F6 = {
    "UHOJ6": (8, 3, 13),
}

FIELDS_961 = {
    "APEG": (4, 0, 8),
    "BIHR99": (6, 0, 8),
    "RWUFR_PJE57": (3, 0, 8),
    "VPNW_PFCS97": (5, 0, 8),
    "XYYPR_DSDIY": (7, 0, 8),
    "YBYXO_GNDXU": (8, 0, 8),
}

FIELDS_96A = {
    "AGF_YMJU": (7, 2, 3),
    "AJVV47": (3, 5, 11),
    "EACO": (3, 1, 4),
    "JPZ": (8, 0, 10),
    "UITV_KBU": (5, 6, 2),
    "XCR_MCMIF98": (7, 7, 1),
    "XXZS_GBZ": (6, 0, 14),
}

FIELDS_96D = {
    "STNC_ZLTF": (8, 0, 32),
    "TELVD_QGPO": (4, 0, 32),
}

FIELDS_976 = {
    "BFZ95": (8, 4, 6),
    "CSUV_EEZ": (1, 0, 8),
    "FRC52": (5, 2, 8),
    "HDR_TTZT66": (2, 0, 8),
    "OJSN_STBT": (3, 0, 8),
    "SVZGN_RHU34": (7, 2, 8),
    "TPJBH_WJWO29": (6, 2, 8),
    "UGI": (4, 2, 6),
}

FIELDS_99D = {
    "BWZ_GYRB57": (8, 4, 3),
    "GTW44": (1, 4, 2),
    "IYZ36": (7, 6, 2),
    "QZZ_JWVBM87": (8, 0, 1),
    "RPSS": (4, 0, 4),
    "UFQRW": (2, 5, 1),
    "VXRHX": (8, 1, 2),
    "XRJNZ_QDA6": (6, 0, 1),
}

FIELDS_9D5 = {
    "LGOA2": (1, 6, 2),
}

FIELDS_A24 = {
    "CTXL_PSNIU": (8, 5, 1),
    "EWNL_LAJL57": (4, 5, 1),
    "FZXN_NESTC38": (4, 1, 3),
    "KCSYM_ANU": (6, 0, 14),
    "LCKB": (2, 6, 10),
    "QHZYI10": (3, 3, 3),
    "QXSA": (8, 4, 1),
    "ROW_YEGFM62": (7, 2, 4),
    "SJPR": (7, 1, 1),
    "UVJ_FPWU15": (8, 6, 1),
    "VCQMG_KTTQ": (3, 0, 1),
    "XOX": (4, 4, 1),
    "ZAE81": (7, 0, 1),
}

FIELDS_A27 = {
    "DOWJ_MIQRP": (1, 7, 1),
    "FSNU_CPLN85": (2, 0, 1),
    "ISBYY66": (2, 1, 1),
    "KNW": (8, 0, 48),
    "XKTI29": (1, 0, 1),
}

FIELDS_A32 = {
    "BEKOW20": (1, 6, 1),
    "GYUFY96": (2, 0, 7),
    "JWLE_TQYK38": (8, 0, 2),
    "KFDG_QHG": (7, 0, 7),
    "KKVZJ89": (4, 0, 16),
    "LNUL37": (2, 7, 7),
    "OCDE": (8, 2, 2),
    "RSL_AEQ99": (6, 0, 14),
}

FIELDS_A78 = {
    "HGA": (2, 2, 1),
    "KKYM53": (2, 4, 12),
    "PAX_BLHUC": (2, 3, 1),
    "PVD": (2, 1, 1),
    "WIYL77": (2, 0, 1),
}

FIELDS_A86 = {
    "NEOFB41": (1, 0, 8),
}

FIELDS_AA3 = {
    "ACLA": (6, 0, 48),
    "AGG_FHIX70": (7, 6, 1),
    "GAF": (7, 5, 1),
    "OGUS": (7, 7, 1),
}

FIELDS_AC9 = {
    "CLB": (20, 7, 1),
    "CLCJQ_RUCZI": (8, 0, 32),
    "NLZP_IMAF": (4, 0, 32),
    "VKI_XYVI77": (30, 1, 1),
    "XRIAY44": (30, 0, 1),
}

FIELDS_AD7 = {
    "DFPTT68": (1, 0, 4),
    "GQQ": (1, 4, 1),
    "HNT_ZSY84": (1, 7, 1),
    "XVK_TSCH16": (1, 7, 1),
}

FIELDS_AEE = {
    "IHEKM": (3, 5, 3),
    "IZBUI": (3, 5, 3),
    "MQVTU": (3, 2, 3),
    "PMXF_LVL38": (2, 0, 16),
    "SEN_TKOR83": (6, 0, 16),
}

FIELDS_B1B = {
    "ALCWY": (7, 3, 3),
    "NHXV": (7, 1, 2),
    "NJOX_XIEYG23": (6, 0, 16),
    "RRX_FKE": (4, 0, 16),
    "RVZGE90": (2, 0, 16),
    "TITST29": (7, 6, 2),
    "ULFMP_EFGH97": (7, 3, 3),
    "YEUS": (2, 0, 16),
}

FIELDS_B4D = {
    "FOT": (3, 0, 8),
    "HNMY_TXM": (4, 0, 8),
    "MQYUB56": (7, 0, 8),
    "QRM": (6, 0, 8),
    "XSTRQ_WZBQD": (5, 0, 8),
    "YJOF_JTBW": (8, 0, 8),
}

FIELDS_B81 = {
    "BXMMT": (8, 0, 8),
    "EVDXH_ZWFD51": (5, 0, 8),
    "GWZKN_DENU": (2, 0, 8),
    "LRR_IJSL": (4, 0, 8),
    "NSLTI_MYGNR": (3, 0, 8),
    "RNIGA_XZASQ0": (1, 0, 8),
    "TNCC47": (7, 0, 8),
    "TWVWB_MUA": (6, 0, 8),
}

FIELDS_B97 = {
    "BZT_QWHTF": (2, 0, 8),
    "CQJKD": (6, 0, 8),
    "GQAXW_CRJ": (4, 0, 8),
    "IHTG_MSAI64": (5, 0, 8),
    "OSAPD_CMUZ": (8, 0, 8),
    "TBYFU_OAGV": (1, 0, 8),
    "UAF_IYM50": (3, 0, 8),
    "ZSIWO_SPYH": (7, 0, 8),
}

FIELDS_BD2 = {
    "CMVX": (7, 0, 5),
    "FPKLG": (8, 0, 8),
    "NLQR33": (1, 0, 8),
}

FIELDS_BD4 = {
    "BJM": (1, 0, 8),
    "EWK": (6, 0, 2),
    "FKS_KGYFP": (2, 0, 8),
    "JPAC_QOHG": (3, 0, 8),
    "JPT": (4, 0, 8),
    "KQQRP_SJPAL14": (8, 0, 8),
    "MBS_GLRJC57": (5, 0, 4),
    "RADN_IXL": (5, 4, 4),
    "TQE_TKFM": (7, 0, 8),
    "TQM": (6, 2, 2),
    "VTDED_LZKR": (6, 4, 4),
}

FIELDS_BDD = {
    "BSPFQ": (2, 0, 8),
    "BVQ29": (7, 0, 8),
    "GNQYT_XXBW26": (4, 0, 8),
    "JZXWU_TPI": (1, 0, 8),
    "NKW": (8, 0, 8),
    "PGGRI_WIEDT": (6, 0, 8),
    "PGHIR_HJYJ": (5, 4, 2),
    "PLRZ_IJDSV": (5, 2, 2),
    "PQMKF_RKRL": (5, 6, 2),
    "VHB_WDGAO19": (3, 0, 8),
    "YZEJ_JWC56": (5, 0, 2),
}

FIELDS_C09 = {
    "ENT_XQJWR": (21, 2, 1),
    "MNTWY_IMK": (6, 0, 1),
    "SFXED76": (6, 1, 1),
}

FIELDS_C1F = {
    "PUE": (4, 0, 3),
}

FIELDS_C37 = {
    "BVOXI_CFWAS": (6, 6, 2),
    "CBN_PGO86": (3, 2, 4),
    "FXP_DRL5": (5, 6, 2),
    "GOPBX71": (4, 6, 2),
    "IZG90": (6, 0, 1),
    "JLJJ": (4, 1, 1),
    "NFEQE_WOEW": (3, 0, 1),
    "NFNA": (7, 1, 1),
    "ODEW": (3, 6, 2),
    "QADV": (6, 1, 1),
    "QUO": (5, 1, 1),
    "RQYMI_PUNOW": (3, 1, 1),
    "SJSO_ZMPX": (5, 2, 4),
    "TND_LSJ19": (4, 2, 4),
    "UDURC_TRS": (6, 2, 4),
    "XKC_VTNMH": (5, 0, 1),
    "ZRT_MSBP": (7, 2, 4),
    "ZSN39": (4, 0, 1),
}

FIELDS_C3B = {
    "AWB_MDKE": (3, 1, 1),
    "ICDD_FJEFI": (3, 6, 2),
    "NVFB": (3, 2, 4),
}

FIELDS_C49 = {
    "ATLH_NFVVC": (8, 0, 4),
    "DBHN": (7, 0, 8),
    "DPT_AUQSH": (8, 4, 4),
    "MQL_MCL40": (3, 4, 4),
    "POTAC27": (5, 0, 8),
    "UKZEE60": (4, 0, 12),
    "XTQND": (6, 0, 8),
}

FIELDS_C59 = {
    "JJVZ": (4, 0, 8),
    "KHZX": (3, 5, 3),
    "MQXHD74": (5, 0, 6),
    "UQLD_YUD": (2, 0, 8),
    "XNQD": (1, 0, 8),
}

FIELDS_C82 = {
    "DYUSL_OWVND23": (1, 0, 8),
    "HGKA": (7, 0, 16),
    "HHIZJ_SMS": (8, 5, 3),
    "KVFRT_LKRK": (2, 0, 8),
    "NXKTH_RGMYR": (3, 0, 8),
    "OOMA_BJTAQ38": (5, 3, 2),
    "QRSSE_BOL33": (7, 0, 16),
}

FIELDS_CA0 = {
    "DYHX_TAUYU39": (8, 0, 32),
    "KZPFP": (1, 0, 8),
    "UJBXZ": (2, 0, 8),
    "YKL": (4, 4, 2),
}

FIELDS_CA8 = {
    "AKWZ57": (8, 0, 32),
    "BHGV96": (3, 0, 1),
    "FLTZ": (3, 1, 7),
    "TXQHH99": (1, 0, 8),
    "VSCD_NNLLG76": (2, 0, 8),
    "XBH": (4, 6, 2),
}

FIELDS_CAC = {
    "FBJG": (8, 0, 32),
    "KGX_GGRQY61": (1, 0, 8),
    "WVAMS": (2, 0, 8),
}

FIELDS_CB7 = {
    "AJU_HMQW40": (2, 0, 8),
    "OUA_MVI": (1, 0, 8),
    "RCFGQ_RWAB67": (3, 0, 8),
}

FIELDS_CBE = {
    "BVX": (2, 0, 8),
    "MICMQ": (7, 0, 16),
    "PRG": (8, 6, 2),
    "RSEK": (1, 0, 8),
    "SQCHN_ZMEE60": (5, 4, 2),
}

FIELDS_CCE = {
    "AGF": (6, 5, 1),
    "BLA_CJVU": (6, 6, 1),
    "CZBJ33": (3, 0, 2),
    "DJZM": (6, 4, 1),
    "HPJCM_BQSQZ": (6, 0, 1),
    "KFM9": (4, 6, 2),
    "NFBDK24": (4, 2, 2),
    "NYSHR_MQN": (6, 1, 1),
    "OIHI_BEYWV85": (6, 2, 1),
    "RXXRI_JJHDB70": (5, 6, 2),
    "TTPW83": (4, 4, 2),
    "UET_KXZC71": (8, 0, 3),
    "URM_LML5": (6, 3, 1),
    "YOF": (8, 4, 1),
    "ZGE10": (8, 3, 1),
}

FIELDS_CD7 = {
    "AKZJ_IPWV29": (4, 3, 1),
    "FIM_TTV": (4, 5, 1),
    "GGB58": (6, 0, 1),
    "KIQOA_TSQZN19": (1, 0, 8),
    "KWHB": (4, 4, 1),
    "OGN": (6, 5, 1),
    "QZF_JWQ": (6, 1, 3),
    "RLNI62": (4, 6, 1),
    "SSYDD": (2, 0, 8),
    "XOYK53": (4, 2, 1),
}

FIELDS_CFC = {
    "DVAHL_TOFP": (2, 0, 8),
    "FIXW_JAM73": (4, 6, 1),
    "UHV83": (6, 0, 3),
    "WGIL": (1, 0, 8),
}

FIELDS_D03 = {
    "CBJ_OXQT": (4, 4, 4),
    "EKPLY_FZM28": (4, 0, 4),
    "LJEDM": (3, 0, 8),
    "MABR_XLA": (1, 0, 8),
    "VAU": (2, 0, 8),
    "WUZB81": (6, 6, 2),
    "XAS": (5, 4, 4),
}

FIELDS_D05 = {
    "DQXT14": (4, 0, 8),
    "GTGY66": (5, 0, 8),
    "MDRI_WEGW": (2, 0, 8),
    "NVDV": (3, 0, 8),
    "PKHAA": (7, 0, 8),
    "TBTBV_UAB": (1, 0, 8),
    "VPECY": (8, 0, 8),
    "WNJF63": (6, 0, 8),
}

FIELDS_D06 = {
    "AYYVA_EUFT": (1, 0, 8),
    "BAOIG_SYF": (8, 2, 1),
    "DAQVL_UTTJJ": (3, 3, 1),
    "EEG_NSOE91": (8, 4, 1),
    "EQY_BZZ": (3, 1, 1),
    "GQDV38": (5, 0, 2),
    "KIU_IIUW": (3, 2, 1),
    "KUCHL39": (5, 4, 2),
    "KVEXA_PJINM4": (3, 0, 1),
    "LISJ_DPBU": (5, 2, 2),
    "LQJFV_FJDPE": (5, 6, 2),
    "MLOI_OJV": (3, 4, 1),
    "PKU": (8, 3, 1),
    "TNU": (8, 1, 1),
    "TZJW": (2, 0, 8),
    "XWHV": (4, 0, 1),
}

FIELDS_D3C = {
    "AWWLS_ESGZP": (4, 4, 4),
    "BCBH": (4, 3, 1),
    "FZKBA_SWE": (4, 1, 1),
    "HFDHV_IRZ": (3, 2, 6),
    "JXWJ93": (6, 2, 3),
    "LWV_SDKJ20": (4, 0, 1),
    "PAKTG": (4, 2, 1),
    "PUKFW_WTZLH": (5, 2, 1),
    "RZPL_QKMIF76": (1, 0, 8),
    "SDPEK": (8, 0, 16),
    "SKZ": (3, 0, 1),
    "SMYSB40": (6, 0, 2),
    "SZM22": (3, 1, 1),
    "ZYI60": (2, 0, 8),
}

FIELDS_D58 = {
    "AIGH_CLIZD": (2, 0, 8),
    "KFUC": (1, 0, 8),
    "LRMD_ZSUY": (8, 0, 32),
    "OXNF": (4, 0, 16),
}

FIELDS_D81 = {
    "BJL": (1, 0, 8),
    "MWPZ_UZFD92": (8, 0, 32),
    "OTIX_LKF51": (4, 0, 8),
    "XDDY_AEV": (2, 0, 8),
}

FIELDS_DBA = {
    "BBLUE_RZDEP71": (2, 0, 8),
    "FATLY_HKXCV": (6, 0, 8),
    "ORJRW_GSFR93": (4, 0, 8),
    "QVC16": (8, 0, 8),
    "QVP_ETJKN": (7, 0, 8),
    "TELYC_FPC": (1, 0, 8),
    "TRFC_EOJIR0": (5, 0, 8),
    "XGAW_LXEI": (3, 0, 8),
}

FIELDS_DDA = {
    "BTCHU_JHXCN": (1, 0, 8),
    "FWJA7": (2, 0, 8),
    "JVRF44": (5, 0, 8),
    "JWJAV_IASV": (7, 0, 8),
    "LNEH_NSVZF10": (3, 0, 8),
    "NWIOJ_MPD73": (6, 0, 8),
    "VHPSE_OUI": (4, 0, 8),
    "XPJYZ45": (8, 0, 8),
}

FIELDS_DF0 = {
    "BJTJL_SQG61": (2, 0, 8),
    "LAFE_VMCEX": (6, 0, 8),
    "LJX_YSTC": (8, 0, 8),
    "LRL35": (3, 0, 8),
    "RRKVD": (1, 0, 8),
    "RYTT": (4, 0, 8),
    "VWIAF97": (5, 0, 8),
    "XQG58": (7, 0, 8),
}

FIELDS_E08 = {
    "DUUBJ": (2, 0, 8),
    "EZR": (4, 4, 4),
    "GTIVY": (1, 0, 8),
    "LCZMA_RDOL": (8, 0, 9),
    "LXECJ53": (3, 0, 4),
    "QIFIP_XKZD": (4, 0, 3),
    "YHV": (6, 0, 9),
}

FIELDS_E13 = {
    "DDHR_MOL": (3, 0, 1),
    "HUCUO_JUNDE4": (2, 0, 8),
    "IZFDV": (7, 0, 2),
    "LZZ41": (8, 5, 3),
    "MULDV_PAT": (1, 0, 8),
    "ULBMI_DOC": (6, 2, 2),
    "WLG_OHLD": (6, 4, 3),
    "XXENU_PTN": (4, 4, 3),
    "YEZT18": (7, 2, 2),
    "YRG": (7, 4, 3),
    "ZKH": (6, 0, 2),
}

FIELDS_E29 = {
    "CCC_DXXL": (8, 0, 9),
    "CKT_CEI": (4, 0, 7),
    "CPOYL": (2, 0, 8),
    "IBE": (1, 0, 8),
    "OHNK": (6, 0, 9),
    "QHTB": (3, 2, 6),
    "TQJO_TNDZW83": (5, 4, 4),
    "UABP_NVDP": (4, 7, 1),
    "XDKN_VILE": (7, 2, 6),
}

FIELDS_E31 = {
    "DZLN_XOMK": (5, 5, 1),
    "GJLYB": (5, 6, 2),
    "JQMR": (4, 0, 3),
    "OWPUF": (3, 4, 1),
    "PLZQI_XNC": (5, 4, 1),
    "QRQ_RAMPB": (1, 0, 8),
    "XALZ_LHX": (2, 0, 8),
    "XYKEB43": (3, 6, 1),
    "YOBJG25": (3, 0, 1),
}

FIELDS_E37 = {
    "ETV": (3, 0, 2),
    "JKDCK": (1, 0, 8),
    "NIUZB_VUM95": (3, 2, 2),
    "TWNF_OLOBX": (2, 0, 8),
}

FIELDS_E3C = {
    "ALRS70": (8, 0, 8),
    "CHY": (1, 0, 8),
    "DEC_FWOC": (5, 0, 8),
    "DIYIW_GTJW": (4, 0, 8),
    "KUIH_AXF": (3, 0, 8),
    "LWCRR_JFWW": (6, 0, 8),
    "QHDG": (7, 0, 8),
    "SBTE_OLLOY17": (2, 0, 8),
}

FIELDS_E6F = {
    "CCJMW": (1, 0, 8),
    "FFKW66": (8, 0, 32),
    "NQB": (4, 0, 8),
    "SCEK_COOVQ99": (2, 0, 8),
}

FIELDS_E72 = {
    "XBRNS": (6, 3, 1),
}

FIELDS_E80 = {
    "BACBU_IUGYS": (3, 0, 1),
    "IGU_IEUJT": (1, 0, 8),
    "SEFVT": (2, 0, 8),
}

FIELDS_E9D = {
    "CYP_HKIB": (6, 0, 2),
    "DNS": (3, 0, 8),
    "HAKLU": (8, 5, 1),
    "HCOO_OCPOK63": (7, 6, 2),
    "MNB": (7, 4, 2),
    "PDNO33": (5, 0, 8),
    "QLWDB_PEW": (8, 4, 1),
    "RTB_UFQ": (6, 2, 2),
    "RYTT_WVLW": (8, 6, 2),
    "TMY_TAVX": (4, 0, 8),
    "VOKLB": (7, 0, 2),
    "VXHP86": (6, 4, 2),
    "WVQ_SXSHV": (6, 6, 2),
    "ZTT": (7, 2, 2),
}

FIELDS_EA2 = {
    "CEQC_IETI32": (1, 0, 8),
    "CETE": (4, 0, 8),
    "DQDV": (8, 0, 4),
    "DTFSX57": (2, 0, 8),
    "FOM": (5, 2, 1),
    "HVOX_FGSXL33": (5, 3, 1),
    "IZW_PFZ": (3, 0, 8),
    "RAVA": (8, 4, 4),
    "RUL": (6, 7, 1),
    "UIKII_IUS98": (7, 4, 4),
    "VSYGQ88": (7, 0, 4),
    "YRHMV_MPIEQ": (5, 1, 1),
    "ZOMV67": (5, 0, 1),
}

FIELDS_EC8 = {
    "APEU_ABVMI42": (7, 3, 3),
    "AQWYP_NMXY": (7, 0, 3),
    "CUOX_EBG75": (8, 0, 3),
    "FOCP_TMF": (6, 0, 9),
    "FYCI_MMK": (5, 6, 1),
    "GFRBM_GJWMD": (8, 3, 3),
    "HAMWY": (8, 7, 1),
    "JIGBA": (1, 0, 8),
    "OIYNW": (4, 0, 9),
    "RYN82": (7, 7, 1),
    "TEM": (3, 4, 4),
    "VGTUD": (2, 0, 8),
    "VJMB_UCLRK58": (8, 6, 1),
    "WFI84": (3, 1, 3),
    "WIDB73": (7, 6, 1),
}

FIELDS_ED1 = {
    "BXE": (4, 7, 1),
    "MCZR": (1, 0, 8),
    "NKZ": (8, 0, 9),
    "PTZ": (7, 2, 6),
    "TBHW": (4, 0, 7),
    "TFSC": (6, 0, 9),
    "UBJ": (5, 4, 4),
    "VQOVR74": (3, 2, 6),
    "ZOABK_KZX15": (2, 0, 8),
}

FIELDS_ED6 = {
    "CDIE": (2, 0, 8),
    "DVSR_KZG": (1, 0, 8),
    "DZU": (6, 2, 2),
    "LRFOH": (6, 6, 1),
    "PCA11": (6, 1, 1),
}

FIELDS_EDE = {
    "EBWS17": (5, 5, 1),
    "GXVK_YDK30": (4, 0, 1),
    "HFTW_TFW": (2, 0, 8),
    "HXO": (4, 1, 1),
    "MHC_SPBN78": (5, 7, 1),
    "MLE_XGUL": (5, 6, 1),
    "ONFY37": (5, 4, 1),
    "QDT97": (3, 5, 1),
    "SPO_AXNX": (8, 0, 24),
    "TFSRH66": (5, 3, 1),
    "ULJ32": (4, 6, 2),
    "VPP85": (3, 0, 2),
    "WZZY_WEGE": (1, 0, 8),
    "YUVG24": (3, 4, 1),
    "ZJLNA": (3, 6, 1),
    "ZYOBD_BRFFZ65": (4, 4, 2),
}

FIELDS_F03 = {
    "BBPX": (6, 6, 1),
    "ELJ_UCA": (8, 1, 3),
    "NSHS": (3, 4, 4),
    "PHCR": (8, 4, 4),
    "QMPZ": (7, 7, 1),
    "WOS_SAOOY90": (8, 0, 1),
}

FIELDS_F46 = {
    "BJNYI_TRSZG": (2, 0, 8),
    "KXBQV6": (5, 0, 24),
    "LOTB22": (8, 0, 24),
    "ZLU_WUAU88": (1, 0, 8),
}

FIELDS_F6C = {
    "EUJFI46": (4, 0, 16),
    "FOO54": (2, 0, 8),
    "LVU_BMU89": (8, 0, 32),
    "SESPZ_VYBB58": (1, 0, 8),
}

FIELDS_F78 = {
    "BQDFU26": (8, 0, 1),
    "DPTU_OWNA92": (4, 1, 7),
    "HPIKZ5": (7, 1, 7),
    "KAD_WNNPX": (3, 6, 2),
    "LOHQ87": (4, 0, 1),
    "LVFF_BZCKN29": (6, 0, 1),
    "PAOS_GJS": (2, 0, 8),
    "PMP_SXTVP7": (3, 5, 1),
    "SKRC82": (3, 2, 2),
    "TGJ_XCVPE20": (5, 0, 1),
    "WQT_DWBOZ": (7, 0, 1),
    "WVOEJ_WMNVU": (5, 1, 7),
    "ZNP_HGRB": (6, 1, 7),
    "ZRGCJ_EPNA19": (1, 0, 8),
    "ZTT": (8, 1, 7),
}

FIELDS_FCE = {
    "EPCHM_XZD47": (5, 0, 16),
    "MYY_UVE72": (7, 0, 16),
    "SHQ": (2, 0, 8),
    "UCWD61": (1, 0, 8),
    "WKD": (3, 0, 8),
}

FIELDS_FD6 = {
    "AVJGQ_QGXMJ": (4, 0, 4),
    "HIU_HRT": (4, 4, 4),
    "MDHP": (6, 0, 16),
    "SXM54": (3, 0, 3),
    "TVOG12": (2, 0, 8),
    "UFOLX95": (1, 0, 8),
}

FIELDS_MAP = {
    "021": FIELDS_021,
    "027": FIELDS_027,
    "077": FIELDS_077,
    "093": FIELDS_093,
    "0A4": FIELDS_0A4,
    "0B9": FIELDS_0B9,
    "0C0": FIELDS_0C0,
    "0C8": FIELDS_0C8,
    "0CF": FIELDS_0CF,
    "0E3": FIELDS_0E3,
    "102": FIELDS_102,
    "125": FIELDS_125,
    "12D": FIELDS_12D,
    "134": FIELDS_134,
    "15C": FIELDS_15C,
    "172": FIELDS_172,
    "1A1": FIELDS_1A1,
    "1CA": FIELDS_1CA,
    "1F5": FIELDS_1F5,
    "227": FIELDS_227,
    "241": FIELDS_241,
    "268": FIELDS_268,
    "28B": FIELDS_28B,
    "29B": FIELDS_29B,
    "2F2": FIELDS_2F2,
    "308": FIELDS_308,
    "32D": FIELDS_32D,
    "33D": FIELDS_33D,
    "348": FIELDS_348,
    "376": FIELDS_376,
    "385": FIELDS_385,
    "3D7": FIELDS_3D7,
    "401": FIELDS_401,
    "419": FIELDS_419,
    "44F": FIELDS_44F,
    "462": FIELDS_462,
    "46D": FIELDS_46D,
    "47C": FIELDS_47C,
    "483": FIELDS_483,
    "484": FIELDS_484,
    "4B2": FIELDS_4B2,
    "4EA": FIELDS_4EA,
    "4F2": FIELDS_4F2,
    "4F7": FIELDS_4F7,
    "50A": FIELDS_50A,
    "529": FIELDS_529,
    "539": FIELDS_539,
    "575": FIELDS_575,
    "58D": FIELDS_58D,
    "5BB": FIELDS_5BB,
    "5D2": FIELDS_5D2,
    "5DA": FIELDS_5DA,
    "5DF": FIELDS_5DF,
    "5E1": FIELDS_5E1,
    "5E4": FIELDS_5E4,
    "5E9": FIELDS_5E9,
    "5FE": FIELDS_5FE,
    "621": FIELDS_621,
    "64B": FIELDS_64B,
    "669": FIELDS_669,
    "670": FIELDS_670,
    "673": FIELDS_673,
    "681": FIELDS_681,
    "682": FIELDS_682,
    "68F": FIELDS_68F,
    "6A6": FIELDS_6A6,
    "6D7": FIELDS_6D7,
    "6DC": FIELDS_6DC,
    "6E4": FIELDS_6E4,
    "706": FIELDS_706,
    "71A": FIELDS_71A,
    "721": FIELDS_721,
    "72A": FIELDS_72A,
    "73C": FIELDS_73C,
    "73E": FIELDS_73E,
    "740": FIELDS_740,
    "755": FIELDS_755,
    "76E": FIELDS_76E,
    "774": FIELDS_774,
    "78A": FIELDS_78A,
    "78D": FIELDS_78D,
    "792": FIELDS_792,
    "7A1": FIELDS_7A1,
    "7B9": FIELDS_7B9,
    "7F2": FIELDS_7F2,
    "803": FIELDS_803,
    "812": FIELDS_812,
    "813": FIELDS_813,
    "846": FIELDS_846,
    "853": FIELDS_853,
    "85E": FIELDS_85E,
    "878": FIELDS_878,
    "8A3": FIELDS_8A3,
    "8EB": FIELDS_8EB,
    "8F6": FIELDS_8F6,
    "961": FIELDS_961,
    "96A": FIELDS_96A,
    "96D": FIELDS_96D,
    "976": FIELDS_976,
    "99D": FIELDS_99D,
    "9D5": FIELDS_9D5,
    "A24": FIELDS_A24,
    "A27": FIELDS_A27,
    "A32": FIELDS_A32,
    "A78": FIELDS_A78,
    "A86": FIELDS_A86,
    "AA3": FIELDS_AA3,
    "AC9": FIELDS_AC9,
    "AD7": FIELDS_AD7,
    "AEE": FIELDS_AEE,
    "B1B": FIELDS_B1B,
    "B4D": FIELDS_B4D,
    "B81": FIELDS_B81,
    "B97": FIELDS_B97,
    "BD2": FIELDS_BD2,
    "BD4": FIELDS_BD4,
    "BDD": FIELDS_BDD,
    "C09": FIELDS_C09,
    "C1F": FIELDS_C1F,
    "C37": FIELDS_C37,
    "C3B": FIELDS_C3B,
    "C49": FIELDS_C49,
    "C59": FIELDS_C59,
    "C82": FIELDS_C82,
    "CA0": FIELDS_CA0,
    "CA8": FIELDS_CA8,
    "CAC": FIELDS_CAC,
    "CB7": FIELDS_CB7,
    "CBE": FIELDS_CBE,
    "CCE": FIELDS_CCE,
    "CD7": FIELDS_CD7,
    "CFC": FIELDS_CFC,
    "D03": FIELDS_D03,
    "D05": FIELDS_D05,
    "D06": FIELDS_D06,
    "D3C": FIELDS_D3C,
    "D58": FIELDS_D58,
    "D81": FIELDS_D81,
    "DBA": FIELDS_DBA,
    "DDA": FIELDS_DDA,
    "DF0": FIELDS_DF0,
    "E08": FIELDS_E08,
    "E13": FIELDS_E13,
    "E29": FIELDS_E29,
    "E31": FIELDS_E31,
    "E37": FIELDS_E37,
    "E3C": FIELDS_E3C,
    "E6F": FIELDS_E6F,
    "E72": FIELDS_E72,
    "E80": FIELDS_E80,
    "E9D": FIELDS_E9D,
    "EA2": FIELDS_EA2,
    "EC8": FIELDS_EC8,
    "ED1": FIELDS_ED1,
    "ED6": FIELDS_ED6,
    "EDE": FIELDS_EDE,
    "F03": FIELDS_F03,
    "F46": FIELDS_F46,
    "F6C": FIELDS_F6C,
    "F78": FIELDS_F78,
    "FCE": FIELDS_FCE,
    "FD6": FIELDS_FD6,
}