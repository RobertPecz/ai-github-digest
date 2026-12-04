# E-mailes feliratkozás – első változat

A `docs/index.html#feliratkozas` szakasz `mailto:` hivatkozással előre kitöltött jelentkezési levelet nyit meg. Nem működik mögötte adatbázis vagy automatikus címrögzítés. A látogatónak el kell küldenie a levelet; a gomb nem mutat félrevezető sikerüzenetet. Ha nincs beállított levelezőprogram, a cím és a szükséges tárgy szövegként is látszik.

## Fenntartói folyamat

1. A beérkező jelentkezés feladójának válaszolj, és igazold vissza a heti válogatás kérését. Csak a jelentkezési levél feladócímét vedd fel; más személy megadott címét ne.
2. A címzetteket a saját, nem nyilvános nyilvántartásodban kezeld. Címeket és jelentkezési leveleket ne tegyél a repóba, Actions-artifactba vagy naplóba.
3. A pénteki automatizálás továbbra is csak a beállított `EMAIL_TO` címre küld. A feliratkozóknak a heti levelet egyenként, kézzel továbbítsd. A webes feliratkozás nem módosítja a workflow címzettjét.
4. Minden továbbított levélhez add hozzá: „Az AI GitHub Digest heti válogatását kérted. Leiratkozáshoz válaszolj erre a levélre »Leiratkozás« tárggyal.”
5. Küldés előtt dolgozd fel a leiratkozásokat. Távolítsd el a kérelmezőt a címzettek közül, majd igazold vissza a leiratkozást. Külön törlési kérés esetén a nálad tárolt jelentkezési levelet is töröld.

## Későbbi automatikus feliratkozás

Automatikus címrögzítéshez külön szolgáltatás szükséges, mert a GitHub Pages statikus tárhely. Hírlevélküldő szolgáltatás bekötésekor együtt kell megoldani a feliratkozást, az e-mailes megerősítést, a heti kézbesítést és a leiratkozást. A szolgáltató beállítása után cserélhető a jelentkezési kártya, és frissítendő a GYIK, valamint az adatkezelési és használati tájékoztató.
