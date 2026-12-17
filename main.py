# BDS
import sqlite3

import pandas as pd

from importer import importer

BASE = "etablissements.db"


def main():
    con = sqlite3.connect(BASE)
    con.execute("PRAGMA foreign_keys = ON")
    with open("schema.sql", encoding="utf-8") as f:
        con.executescript(f.read())
    importer(con)
    with open("vues.sql", encoding="utf-8") as f:
        con.executescript(f.read())
    nb = con.execute(
        "SELECT COUNT(*) FROM sqlite_master WHERE type = 'view'"
    ).fetchone()[0]
    print("vues", nb)

    # calcul de la borne max pour seuil.
    with open("requetes/college_rep_ips.sql", encoding="utf-8") as f:
        etab = pd.read_sql(f.read(), con)

        q1 = etab["ips"].quantile(0.25)
        q3 = etab["ips"].quantile(0.75)
        bmax = q3 + 1.5 * (q3 - q1)
        datas = {"q1": q1, "q3": q3, "bmax": bmax}
        datas = pd.DataFrame([datas])
        datas.to_sql(
            name="indicateur_rep",
            con=con,
            if_exists="replace",
            index=False,
        )
        print(datas)

    con.close()


if __name__ == "__main__":
    main()
