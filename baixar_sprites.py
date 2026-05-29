#!/usr/bin/env python3
"""
Baixa sprites de monstros do Ragnarok Online do iROWiki.
Salva em ./sprites/ no mesmo diretório do script.
"""

import urllib.request
import os
import time
import sys

MONSTER_IDS = [
    1002,1003,1004,1005,1006,1007,1008,1009,1010,1011,1012,1013,1014,1015,
    1016,1017,1018,1019,1020,1021,1022,1023,1024,1025,1026,1027,1028,1029,
    1030,1031,1032,1033,1034,1035,1036,1037,1038,1039,1040,1041,1042,1043,
    1044,1045,1046,1047,1048,1049,1050,1051,1052,1053,1054,1055,1056,1057,
    1058,1059,1060,1061,1062,1063,1064,1065,1066,1067,1068,1069,1070,1071,
    1072,1073,1074,1075,1076,1077,1078,1079,1080,1081,1082,1083,1084,1085,
    1086,1087,1088,1089,1090,1091,1092,1093,1094,1095,1096,1097,1098,1099,
    1100,1101,1102,1103,1104,1105,1106,1107,1108,1109,1110,1111,1112,1113,
    1114,1115,1116,1117,1118,1119,1120,1121,1122,1123,1124,1125,1126,1127,
    1128,1129,1130,1131,1132,1133,1134,1135,1136,1138,1139,1140,1141,1142,
    1143,1144,1145,1146,1147,1148,1150,1151,1152,1153,1154,1155,1156,1157,
    1158,1159,1160,1161,1162,1163,1164,1165,1166,1167,1168,1169,1170,1171,
    1172,1173,1174,1175,1176,1177,1178,1179,1180,1181,1182,1183,1184,1185,
    1186,1187,1188,1189,1190,1191,1192,1193,1194,1195,1196,1197,1198,1199,
    1200,1206,1212,1213,1214,1215,1216,1217,1218,1219,1220,1221,1222,1223,
    1224,1225,1226,1227,1229,1230,1232,1233,1234,1235,1236,1238,1239,1240,
    1241,1242,1243,1244,1245,1246,1247,1248,1252,1253,1254,1255,1258,1259,
    1260,1261,1262,1263,1264,1265,1266,1267,1268,1269,1270,1271,1272,1273,
    1274,1276,1278,1279,1280,1281,1282,1283,1284,1285,1294,1297,1298,1299,
    1300,1301,1302,1303,1304,1306,1307,1308,1309,1310,1311,1312,1313,1314,
    1315,1317,1318,1319,1321,1322,1327,1329,1332,1333,1334,1336,1337,1338,
    1339,1340,1341,1342,1343,1347,1348,1349,1350,1352,1357,1362,1364,1373,
    1374,1378,1379,1380,1381,1382,1383,1384,1385,1386,1387,1388,1389,1390,
    1391,1392,1393,1394,1395,1396,1397,1398,1399,1400,1401,1402,1403,1404,
    1410,1411,1415,1420,1421,1422,1442,1444,1445,1446,1447,1448,1449,1450,
    1451,1452,1453,1455,1456,1457,1458,1460,1461,1462,1467,1469,1472,1473,
    1474,1475,1476,1477,1478,1479,1480,1481,
]

PRIMARY_URL   = "https://db.irowiki.org/image/monster/{id}.gif"
FALLBACK_URL  = "https://static.divine-pride.net/images/mobs/gif/{id}.gif"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/124.0.0.0 Safari/537.36",
    "Referer": "https://db.irowiki.org/",
}

# Tamanho mínimo em bytes para considerar imagem válida (ícone de erro tem ~1KB)
MIN_VALID_SIZE = 1500

def download_one(monster_id: int, out_dir: str) -> str:
    """Retorna 'ok', 'fallback', ou 'falhou'."""
    dest = os.path.join(out_dir, f"{monster_id}.gif")
    if os.path.exists(dest) and os.path.getsize(dest) > MIN_VALID_SIZE:
        return "cached"

    for label, url_tpl in [("iROWiki", PRIMARY_URL), ("Divine Pride", FALLBACK_URL)]:
        url = url_tpl.format(id=monster_id)
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = resp.read()
            if len(data) > MIN_VALID_SIZE:
                with open(dest, "wb") as f:
                    f.write(data)
                return "ok" if label == "iROWiki" else "fallback"
        except Exception:
            pass  # tenta próxima fonte

    return "falhou"


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(script_dir, "sprites")
    os.makedirs(out_dir, exist_ok=True)

    total = len(MONSTER_IDS)
    ok = fallback = cached = failed = 0

    print(f"Baixando {total} sprites para: {out_dir}\n")

    for i, mid in enumerate(MONSTER_IDS, 1):
        result = download_one(mid, out_dir)

        if result == "ok":       ok += 1;       tag = "✓"
        elif result == "fallback": fallback += 1; tag = "~"
        elif result == "cached":  cached += 1;   tag = "="
        else:                     failed += 1;   tag = "✗"

        pct = int(i / total * 40)
        bar = "█" * pct + "░" * (40 - pct)
        sys.stdout.write(f"\r[{bar}] {i}/{total}  {tag} {mid}   ")
        sys.stdout.flush()

        if result not in ("cached",):
            time.sleep(0.15)   # pausa gentil entre requests

    print(f"\n\nConcluído!")
    print(f"  ✓ iROWiki:      {ok}")
    print(f"  ~ Divine Pride: {fallback}")
    print(f"  = Já existiam:  {cached}")
    print(f"  ✗ Falharam:     {failed}")
    print(f"\nSprites salvos em: {out_dir}")
    print("Agora abra ro-tournament.html no navegador — as imagens vão aparecer!")


if __name__ == "__main__":
    main()
