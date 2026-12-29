# Registro de cambios

El formato sigue [Keep a Changelog](https://keepachangelog.com/es/1.1.0/). El
versionado sigue [Semantic Versioning](https://semver.org/lang/es/) adaptado a
datos según [Versionado y estabilidad](versioning.md).

## Sin publicar

### Corregido

- La documentación daba como límite por repositorio de jsDelivr 150 MB, que es
  el de los paquetes de npm. Para los repositorios de GitHub son 50 MB.
- Publicar varias releases de datos a la vez ya no deja que una más antigua se
  quede con la marca «Latest» de GitHub.
- `geoworld` (npm): los proyectos TypeScript con la resolución de módulos
  antigua `node10` no encontraban los tipos de `geoworld/node`.

### Cambiado

- **`geoworld` 0.2.0 para Python** (etiqueta `python-v0.2.0`) usa por defecto
  los datos `1.5.0`, y su tipo `Terms` incluye `adm3` y `adm4`. `geoworld`
  0.1.0 usa por defecto los datos `1.3.0`: pásale `version="1.5.0"` para leer
  los niveles intermedios y las correcciones de la 1.5.0.
- **Los paquetes JavaScript**, `geoworld` y sus adaptadores para Leaflet,
  MapLibre y React, usan por defecto los datos `1.5.0` en su primera versión
  para npm, la `0.2.0`.
- `publish-js.yml` publica en npm mediante trusted publishing, con Node 24 y
  sin ningún token guardado. La primera versión de cada paquete se publica a
  mano, porque npm necesita que el paquete exista antes de confiar en un
  workflow. El CI prueba los paquetes JavaScript también con Node 24.
- Más palabras clave en los paquetes de npm y PyPI, para que los encuentre
  quien busque estados, provincias o municipios.

## [1.5.0] — 2026-12-24

Correcciones en 21 países: unidades archivadas bajo el padre equivocado,
contornos de primer nivel redibujados y nombres arreglados. **224 unidades
cambian de padre y de `id`, diez distritos de Nepal cambian de nombre y de `id`,
y el primer nivel de ocho países pasa de dominio público a exigir atribución.**
Los archivos de los otros 222 territorios son idénticos a los de la 1.4.0.

### Corregido — las provincias de Argentina

- **El ADM1 tiene ahora Entre Ríos (`ARG:ADM1:AR-E`) y, con ella, las 24
  jurisdicciones.** La fuente la había dibujado como parte de Buenos Aires, y
  la Ciudad Autónoma sobre los suburbios de su oeste.
- **Los 24 contornos se dibujan ahora a partir de los departamentos** del nivel
  municipal, así que provincias y departamentos comparten sus bordes. Los ids
  no cambian. El archivo pasa de 0,1 a 1,5 MB, su licencia es la de los
  departamentos (CC BY 3.0 IGO en lugar de CC BY 2.5) y sus features ya no
  llevan `src_shape_id`.
- 39 departamentos cambian de provincia, entre ellos los 17 de Entre Ríos,
  11 partidos del Gran Buenos Aires que estaban en la Ciudad y 8 comunas de la
  Ciudad que no estaban en ninguna; `ARG/ADM2/unassigned.geojson` desaparece.
  Están en la tabla de la sección siguiente.
- La Rioja ya no se llama «La Roja».

### Corregido — el primer nivel de Corea del Sur, Irak y Bután

- **Sus 55 contornos de primer nivel se dibujan ahora a partir del nivel
  municipal**, como los de Argentina. La fuente los tenía desplazados o
  demasiado pequeños, sobre todo los de las ciudades: Bagdad medía 915 km² y
  ahora 5.114; Gwangju, 133 y ahora 509. Los nombres y los ids no cambian.
- **La licencia de estos archivos ADM1 cambia con su fuente.** Los de Corea del
  Sur (CC BY 3.0) e Irak (CC BY 3.0 IGO) eran de dominio público y **ahora
  exigen atribución**; el de Bután pasa de CC BY 3.0 a CC BY 3.0 IGO. Sus
  features ya no llevan `src_shape_id`.

### Corregido — el primer nivel de otros 12 países

- **279 contornos de primer nivel se dibujan ahora a partir del nivel
  inferior**, como los de Argentina: Afganistán, Bangladés, Bélgica, Benín,
  Brasil, China, Dinamarca, Ecuador, las Islas Salomón, Perú, la República
  Dominicana y Vietnam. La fuente los tenía desplazados, hasta varios
  kilómetros, o demasiado simplificados: ninguna de las tres regiones de
  Bélgica llegaba a 70 puntos. Medido con los límites de OCHA, todos los
  países mejoran. Los ids no cambian y la mayoría de los archivos crece (el de
  Brasil, de 1,6 a 2,9 MB).
- **La licencia de estos archivos ADM1 cambia con su fuente.** Seis eran de
  dominio público y **ahora exigen atribución**: Bangladés, Ecuador, las Islas
  Salomón, Perú y Vietnam (CC BY 3.0 IGO), y la República Dominicana
  (CC BY 4.0). El de Brasil pasa de CC BY 2.5 a CC BY 3.0 IGO, y el de Dinamarca
  de CC BY 4.0 a dominio público. Sus features ya no llevan `src_shape_id`.
- Đà Nẵng y Khánh Hòa, en Vietnam, ya no incluyen islotes de las Paracel y las
  Spratly, cuyos distritos no tienen provincia. El lago Junín, en Perú, no está
  en ningún departamento, como tampoco en ninguna provincia.
- **Nombres de primer nivel con erratas, corregidos** sin cambio de id: Rio de
  Janeiro (Jeneiro), Rio Grande do Norte (Granda), Rajshahi (Rajshani), Ghazni
  (Ghanzi), Atlantique (Atlanique), Thimphu (Thimpu), Hermanas Mirabal
  (Hermanas) y Hà Nội, que acababa en un tabulador.

### Corregido — unidades bajo el padre equivocado en otros 11 países

- **52 unidades cambian de padre**, por la misma razón que los municipios de
  Brasil de más abajo. Cada una se comprobó con dos conjuntos de datos de OCHA,
  el registro de unidades y los límites, y solo se movió donde ambos coinciden.
- Cambian los mismos campos que en Brasil: el archivo de parte, `adm1ISO`,
  `parentISO`, `parentID` y el `id` de la feature. **Si guardas alguno de estos
  ids, actualízalo** con esta tabla, que incluye los 39 de Argentina. Ningún id
  pasa a significar otro lugar.
- Desaparecen las partes `unassigned` de Fiyi, Micronesia y las Islas Salomón.

| Prefijo del id | Unidad | Id antiguo | Id nuevo |
|---|---|---|---|
| `AFG:ADM2:` | Feroz Nakhchir | `AF-BAL.feroz-nakhchir` | `AF-SAM.feroz-nakhchir` |
| `AFG:ADM2:` | Jaghatu | `AF-GHA.jaghatu` | `AF-WAR.jaghatu` |
| `AFG:ADM2:` | Mahmudi Raqi | `AF-PAR.mahmudi-raqi` | `AF-KAP.mahmudi-raqi` |
| `AFG:ADM2:` | Naw Bahar | `AF-GHA.naw-bahar` | `AF-ZAB.naw-bahar` |
| `AFG:ADM2:` | Rukha | `AF-KAP.rukha` | `AF-PAN.rukha` |
| `AFG:ADM2:` | Unaba | `AF-KAP.unaba` | `AF-PAN.unaba` |
| `ARG:ADM2:` | Colón | `AR-B.colon-2` | `AR-E.colon` |
| `ARG:ADM2:` | Comuna 1 | `unassigned.comuna-1` | `AR-C.comuna-1` |
| `ARG:ADM2:` | Comuna 13 | `unassigned.comuna-13` | `AR-C.comuna-13` |
| `ARG:ADM2:` | Comuna 14 | `unassigned.comuna-14` | `AR-C.comuna-14` |
| `ARG:ADM2:` | Comuna 2 | `unassigned.comuna-2` | `AR-C.comuna-2` |
| `ARG:ADM2:` | Comuna 3 | `unassigned.comuna-3` | `AR-C.comuna-3` |
| `ARG:ADM2:` | Comuna 4 | `unassigned.comuna-4` | `AR-C.comuna-4` |
| `ARG:ADM2:` | Comuna 5 | `unassigned.comuna-5` | `AR-C.comuna-5` |
| `ARG:ADM2:` | Comuna 6 | `unassigned.comuna-6` | `AR-C.comuna-6` |
| `ARG:ADM2:` | Concordia | `AR-B.concordia` | `AR-E.concordia` |
| `ARG:ADM2:` | Diamante | `AR-B.diamante` | `AR-E.diamante` |
| `ARG:ADM2:` | Federación | `AR-B.federacion` | `AR-E.federacion` |
| `ARG:ADM2:` | Federal | `AR-B.federal` | `AR-E.federal` |
| `ARG:ADM2:` | Feliciano | `AR-B.feliciano` | `AR-E.feliciano` |
| `ARG:ADM2:` | General San Martín | `AR-C.general-san-martin` | `AR-B.general-san-martin` |
| `ARG:ADM2:` | Gualeguay | `AR-B.gualeguay` | `AR-E.gualeguay` |
| `ARG:ADM2:` | Gualeguaychú | `AR-B.gualeguaychu` | `AR-E.gualeguaychu` |
| `ARG:ADM2:` | Hurlingham | `AR-C.hurlingham` | `AR-B.hurlingham` |
| `ARG:ADM2:` | Islas del Ibicuy | `AR-B.islas-del-ibicuy` | `AR-E.islas-del-ibicuy` |
| `ARG:ADM2:` | Ituzaingó | `AR-C.ituzaingo` | `AR-B.ituzaingo` |
| `ARG:ADM2:` | Juan B. Alberdi | `AR-K.juan-b-alberdi` | `AR-T.juan-b-alberdi` |
| `ARG:ADM2:` | La Matanza | `AR-C.la-matanza` | `AR-B.la-matanza` |
| `ARG:ADM2:` | La Paz | `AR-B.la-paz` | `AR-E.la-paz` |
| `ARG:ADM2:` | Lanús | `AR-C.lanus` | `AR-B.lanus` |
| `ARG:ADM2:` | Lomas de Zamora | `AR-C.lomas-de-zamora` | `AR-B.lomas-de-zamora` |
| `ARG:ADM2:` | Morón | `AR-C.moron` | `AR-B.moron` |
| `ARG:ADM2:` | Nogoya | `AR-B.nogoya` | `AR-E.nogoya` |
| `ARG:ADM2:` | Paraná | `AR-B.parana` | `AR-E.parana` |
| `ARG:ADM2:` | Rivadavia | `AR-X.rivadavia` | `AR-G.rivadavia` |
| `ARG:ADM2:` | San Isidro | `AR-C.san-isidro` | `AR-B.san-isidro` |
| `ARG:ADM2:` | San Miguel | `AR-C.san-miguel` | `AR-B.san-miguel` |
| `ARG:ADM2:` | San Salvador | `AR-B.san-salvador` | `AR-E.san-salvador` |
| `ARG:ADM2:` | Tafí del Valle | `AR-K.tafi-del-valle` | `AR-T.tafi-del-valle` |
| `ARG:ADM2:` | Tala | `AR-B.tala` | `AR-E.tala` |
| `ARG:ADM2:` | Tres de Febrero | `AR-C.tres-de-febrero` | `AR-B.tres-de-febrero` |
| `ARG:ADM2:` | Uruguay | `AR-B.uruguay` | `AR-E.uruguay` |
| `ARG:ADM2:` | Vicente López | `AR-C.vicente-lopez` | `AR-B.vicente-lopez` |
| `ARG:ADM2:` | Victoria | `AR-B.victoria` | `AR-E.victoria` |
| `ARG:ADM2:` | Villaguay | `AR-B.villaguay` | `AR-E.villaguay` |
| `BGD:ADM3:` | Zianagar | `BD-D.zianagar` | `BD-A.zianagar` |
| `BTN:ADM2:` | Bapisa | `BT-15.bapisa` | `BT-23.bapisa` |
| `BTN:ADM2:` | Bartsham | `BT-TY.bartsham` | `BT-41.bartsham` |
| `BTN:ADM2:` | Chokhorling | `BT-45.chokhorling` | `BT-43.chokhorling` |
| `BTN:ADM2:` | Dechhenling | `BT-45.dechhenling` | `BT-43.dechhenling` |
| `BTN:ADM2:` | Goenshari | `BT-15.goenshari` | `BT-23.goenshari` |
| `BTN:ADM2:` | Gomdar | `BT-41.gomdar` | `BT-45.gomdar` |
| `BTN:ADM2:` | Jigmichhoeling | `BT-32.jigmichhoeling` | `BT-31.jigmichhoeling` |
| `BTN:ADM2:` | Kabjisa | `BT-15.kabjisa` | `BT-23.kabjisa` |
| `BTN:ADM2:` | Lhamoizingkha | `BT-31.lhamoizingkha` | `BT-22.lhamoizingkha` |
| `BTN:ADM2:` | Mewang | `BT-11.mewang` | `BT-15.mewang` |
| `BTN:ADM2:` | Nanong | `BT-41.nanong` | `BT-43.nanong` |
| `BTN:ADM2:` | Nichula | `BT-31.nichula` | `BT-22.nichula` |
| `BTN:ADM2:` | Norbugang | `BT-45.norbugang` | `BT-43.norbugang` |
| `BTN:ADM2:` | Soe | `BT-11.soe` | `BT-15.soe` |
| `BTN:ADM2:` | Talo | `BT-15.talo` | `BT-23.talo` |
| `BTN:ADM2:` | Toepisa | `BT-15.toepisa` | `BT-23.toepisa` |
| `BEL:ADM4:` | Flobecq | `BE-VLG.flobecq` | `BE-WAL.flobecq` |
| `BEL:ADM4:` | Mesen | `BE-WAL.mesen` | `BE-VLG.mesen` |
| `BEL:ADM4:` | Spiere-Helkijn | `BE-WAL.spiere-helkijn` | `BE-VLG.spiere-helkijn` |
| `CMR:ADM2:` | Sanaga-Maritime | `unassigned.sanaga-maritime` | `CM-LT.sanaga-maritime-2` |
| `KOR:ADM2:` | Dalseong-gun | `KR-47.dalseong-gun` | `KR-27.dalseong-gun` |
| `KOR:ADM2:` | Dong-gu | `KR-44.dong-gu` | `KR-30.dong-gu` |
| `KOR:ADM2:` | Dong-gu [East District] | `KR-46.dong-gu-east-district` | `KR-29.dong-gu-east-district` |
| `KOR:ADM2:` | Eunpyeong-gu | `KR-41.eunpyeong-gu` | `KR-11.eunpyeong-gu` |
| `KOR:ADM2:` | Ganghwa-gun | `KR-41.ganghwa-gun` | `KR-28.ganghwa-gun` |
| `KOR:ADM2:` | Gangseo-gu | `KR-48.gangseo-gu` | `KR-26.gangseo-gu` |
| `KOR:ADM2:` | Gijang-gun | `KR-48.gijang-gun` | `KR-26.gijang-gun` |
| `KOR:ADM2:` | Gwangsan-gu | `KR-46.gwangsan-gu` | `KR-29.gwangsan-gu` |
| `KOR:ADM2:` | Gyeyang-gu | `KR-41.gyeyang-gu` | `KR-28.gyeyang-gu` |
| `KOR:ADM2:` | Nam-gu [South District] | `KR-46.nam-gu-south-district` | `KR-29.nam-gu-south-district` |
| `KOR:ADM2:` | Ongjin-gun | `KR-41.ongjin-gun` | `KR-28.ongjin-gun` |
| `KOR:ADM2:` | Seo-gu [West District] | `KR-41.seo-gu-west-district` | `KR-28.seo-gu-west-district` |
| `KOR:ADM2:` | Seo-gu [West District] | `KR-46.seo-gu-west-district` | `KR-29.seo-gu-west-district` |
| `KOR:ADM2:` | Uljin-gun | `KR-42.uljin-gun` | `KR-47.uljin-gun` |
| `FJI:ADM2:` | Rotuma | `unassigned.rotuma` | `FJ-E.rotuma` |
| `IRQ:ADM2:` | Al-Hindiya | `IQ-BB.al-hindiya` | `IQ-KA.al-hindiya` |
| `IRQ:ADM2:` | Al-Kadhmiyah | `IQ-SD.al-kadhmiyah` | `IQ-BG.al-kadhmiyah` |
| `IRQ:ADM2:` | Al-Mada'in | `IQ-DI.al-mada-in` | `IQ-BG.al-mada-in` |
| `IRQ:ADM2:` | Al-Mahmoudiya | `IQ-BB.al-mahmoudiya` | `IQ-BG.al-mahmoudiya` |
| `SLB:ADM2:` | Malaita Outer Island | `unassigned.malaita-outer-island` | `SB-ML.malaita-outer-island` |
| `SLB:ADM2:` | Temotu Pele | `unassigned.temotu-pele` | `SB-TE.temotu-pele` |
| `SLB:ADM2:` | Ulawa-Ugi | `SB-ML.ulawa-ugi` | `SB-MK.ulawa-ugi` |
| `SLB:ADM2:` | West Honiara | `SB-GU.west-honiara` | `SB-CT.west-honiara` |
| `FSM:ADM2:` | Eauripik | `unassigned.eauripik` | `FM-YAP.eauripik` |
| `DOM:ADM2:` | Sabana Iglesia | `DO-13.sabana-iglesia` | `DO-25.sabana-iglesia` |

### Corregido — los nombres de Nepal y las provincias de Bolivia

- **Diez de los 75 distritos de Nepal cambian de nombre y de `id`.** Seis
  llevaban el nombre de otro distrito o el de una mitad, y cuatro tenían
  erratas. Todos los ids empiezan por `NPL:ADM2:`. Los verdaderos Bara, Saptari
  y Jajarkot conservan un id numerado, para que los antiguos nunca apunten a
  otro distrito.

| Nombre publicado | Nombre ahora | Id antiguo | Id nuevo |
|---|---|---|---|
| Baijura | Bajura | `NP-P7.baijura` | `NP-P7.bajura` |
| Dadeidhura | Dadeldhura | `NP-P7.dadeidhura` | `NP-P7.dadeldhura` |
| Jajarkot | Dailekh | `NP-P6.jajarkot` | `NP-P6.dailekh` |
| Rukum_W | Jajarkot | `NP-P6.rukum-w` | `NP-P6.jajarkot-2` |
| Kabherepalanchok | Kavrepalanchok | `NP-P3.kabherepalanchok` | `NP-P3.kavrepalanchok` |
| Bara | Parsa | `NP-P2.bara` | `NP-P2.parsa` |
| Rukum_E | Rukum | `NP-P6.rukum-e` | `NP-P6.rukum` |
| Nawalapur | Rupandehi | `NP-P5.nawalapur` | `NP-P5.rupandehi` |
| Saptari | Siraha | `NP-P2.saptari` | `NP-P2.siraha` |
| Synagja | Syangja | `NP-P4.synagja` | `NP-P4.syangja` |

- **El ADM2 de Bolivia tiene sus 112 provincias.** Las cuatro llamadas Cercado
  eran una sola feature: `BOL:ADM2:BO-B.cercado` es ahora solo la del Beni, y
  `BO-C.cercado` (Cochabamba), `BO-O.cercado` (Oruro) y `BO-T.cercado` (Tarija)
  son nuevas. Gualberto Villarroel venía en dos piezas:
  `BO-L.gualberto-villarroel` es ahora la provincia entera y
  `BO-L.gualberto-villarroe` desaparece.

### Corregido — distritos de China y Vietnam en la provincia equivocada

- **49 de los 2.391 condados de China y 23 de los 708 distritos de Vietnam
  cambian de provincia**, por la misma causa que los municipios de Brasil de más
  abajo: 64 fronterizos estaban archivados en una vecina (Vu Thu, de Thái Bình,
  estaba en Nam Định), y ocho insulares en ninguna. Linzhang, de Hebei, estaba
  en Henan y además llevaba el nombre de su vecino de allí, Anyangxian.
- Las provincias son las de los códigos oficiales de cada país, leídos de
  recopilaciones públicas: los del Ministerio de Asuntos Civiles para China
  ([areacodes](https://github.com/yescallop/areacodes)) y los de la Oficina
  General de Estadística, previos a la reforma de 2025, para Vietnam
  ([hanhchinhvn](https://github.com/madnh/hanhchinhvn)).
- Cambian los mismos campos que en Brasil: el archivo de parte, `adm1ISO`,
  `parentISO`, `parentID` y el `id` de la feature. **Si guardas alguno de estos
  ids, actualízalo** con las tablas de abajo. Ningún id pasa a designar otro
  lugar.
- `CHN/ADM2/unassigned.geojson` desaparece. El de Vietnam conserva a propósito
  dos distritos insulares en disputa, Hoang Sa y Truong Sa, sin provincia. Ver
  [Fronteras disputadas](disputed-boundaries.md).

China; todos los ids empiezan por `CHN:ADM2:`.

| Condado | Id antiguo | Id nuevo |
|---|---|---|
| Banmaxian | `CN-SC.banmaxian` | `CN-QH.banmaxian-2` |
| Caoxian | `CN-HA.caoxian` | `CN-SD.caoxian` |
| Changhaixian | `unassigned.changhaixian` | `CN-LN.changhaixian-3` |
| Changhaixian | `unassigned.changhaixian-2` | `CN-LN.changhaixian-4` |
| Changhaixian | `unassigned.changhaixian-3` | `CN-LN.changhaixian-5` |
| Changwuxian | `CN-GS.changwuxian` | `CN-SN.changwuxian` |
| Cixian | `CN-HA.cixian` | `CN-HE.cixian` |
| Dachanghuizuzizhixian | `CN-BJ.dachanghuizuzizhixian` | `CN-HE.dachanghuizuzizhixian` |
| Daishanxian | `unassigned.daishanxian` | `CN-ZJ.daishanxian` |
| Dangshanxian | `CN-HA.dangshanxian` | `CN-AH.dangshanxian` |
| Daxingxian | `CN-HE.daxingxian` | `CN-BJ.daxingxian` |
| Dongmingxian | `CN-HA.dongmingxian` | `CN-SD.dongmingxian` |
| Fengxian | `CN-AH.fengxian` | `CN-JS.fengxian` |
| Gaochunxian | `CN-AH.gaochunxian` | `CN-JS.gaochunxian` |
| Huayingshi | `CN-CQ.huayingshi` | `CN-SC.huayingshi` |
| Huayuanxian | `CN-GZ.huayuanxian` | `CN-HN.huayuanxian` |
| Jiangpuxian | `CN-AH.jiangpuxian` | `CN-JS.jiangpuxian` |
| Jinghaixian | `CN-HE.jinghaixian` | `CN-TJ.jinghaixian` |
| Jingjingxian | `CN-SX.jingjingxian` | `CN-HE.jingjingxian` |
| Jingyuanxian | `CN-GS.jingyuanxian-2` | `CN-NX.jingyuanxian` |
| Junlianxian | `CN-YN.junlianxian` | `CN-SC.junlianxian` |
| Lingtaixian | `CN-SN.lingtaixian` | `CN-GS.lingtaixian` |
| Linquanxian | `CN-HA.linquanxian` | `CN-AH.linquanxian` |
| Linzhangxian | `CN-HA.anyangxian-2` | `CN-HE.linzhangxian` |
| Maquxian | `CN-QH.maquxian` | `CN-GS.maquxian` |
| Ninggangxian | `CN-HN.ninggangxian` | `CN-JX.ninggangxian` |
| Pingluxian | `CN-HA.pingluxian` | `CN-SX.pingluxian` |
| Qingpuxian | `CN-ZJ.qingpuxian` | `CN-SH.qingpuxian` |
| Rongchangxian | `CN-SC.rongchangxian` | `CN-CQ.rongchangxian` |
| Shengsixian | `unassigned.shengsixian` | `CN-ZJ.shengsixian` |
| Shexian | `CN-SX.shexian` | `CN-HE.shexian` |
| Shishoushi | `CN-HN.shishoushi` | `CN-HB.shishoushi` |
| Shuiningxian | `CN-AH.shuiningxian` | `CN-JS.shuiningxian` |
| Sipingshi | `CN-LN.sipingshi` | `CN-JL.sipingshi` |
| Susongxian | `CN-HB.susongxian` | `CN-AH.susongxian` |
| Tongchengxian | `CN-HN.tongchengxian` | `CN-HB.tongchengxian` |
| Weishanxian | `CN-JS.weishanxian` | `CN-SD.weishanxian` |
| Weixian | `CN-HA.weixian` | `CN-HE.weixian-3` |
| Wuqiaoxian | `CN-SD.wuqiaoxian` | `CN-HE.wuqiaoxian` |
| Wushengxian | `CN-CQ.wushengxian` | `CN-SC.wushengxian` |
| Xianhaexian | `CN-TJ.xianhaexian` | `CN-HE.xianhaexian` |
| Xichuanxian | `CN-HB.xichuanxian` | `CN-HA.xichuanxian` |
| Xinxian | `CN-HB.xinxian` | `CN-HA.xinxian` |
| Yanshanxian | `CN-SD.yanshanxian` | `CN-HE.yanshanxian` |
| Yunchengxian | `CN-HA.yunchengxian` | `CN-SX.yunchengxian` |
| Yutianxian | `CN-TJ.yutianxian` | `CN-HE.yutianxian` |
| Zhengningxian | `CN-SN.zhengningxian` | `CN-GS.zhengningxian` |
| Zhenpingxian | `CN-CQ.zhenpingxian` | `CN-SN.zhenpingxian` |
| Zhuxixian | `CN-CQ.zhuxixian` | `CN-HB.zhuxixian` |

Vietnam; todos los ids empiezan por `VNM:ADM2:`.

| Distrito | Id antiguo | Id nuevo |
|---|---|---|
| An Duong | `VN-61.an-duong` | `VN-HP.an-duong` |
| An Lao | `VN-61.an-lao` | `VN-HP.an-lao` |
| Bach Long Vi | `unassigned.bach-long-vi` | `VN-HP.bach-long-vi` |
| Binh Giang | `VN-66.binh-giang` | `VN-61.binh-giang` |
| Chau Thanh | `VN-CT.chau-thanh` | `VN-73.chau-thanh` |
| Chau Thanh A | `VN-CT.chau-thanh-a` | `VN-73.chau-thanh-a` |
| Con Co | `unassigned.con-co` | `VN-25.con-co` |
| Dong Trieu | `VN-61.dong-trieu` | `VN-13.dong-trieu` |
| Hiep Hoa | `VN-HN.hiep-hoa` | `VN-54.hiep-hoa` |
| Hung Yen | `VN-63.hung-yen` | `VN-66.hung-yen` |
| Khoai Chau | `VN-HN.khoai-chau` | `VN-66.khoai-chau` |
| Me Linh | `VN-70.me-linh` | `VN-HN.me-linh` |
| My Duc | `VN-14.my-duc` | `VN-HN.my-duc` |
| Phu Quy | `unassigned.phu-quy` | `VN-40.phu-quy` |
| Quang Yen | `VN-HP.quang-yen` | `VN-13.quang-yen` |
| Son Tay | `VN-28.son-tay` | `VN-29.son-tay` |
| Song Lo | `VN-68.song-lo` | `VN-70.song-lo` |
| Thanh Mien | `VN-66.thanh-mien` | `VN-61.thanh-mien` |
| Tu Son | `VN-HN.tu-son` | `VN-56.tu-son` |
| Van Giang | `VN-HN.van-giang` | `VN-66.van-giang` |
| Vinh Tuong | `VN-HN.vinh-tuong` | `VN-70.vinh-tuong` |
| Vu Thu | `VN-67.vu-thu` | `VN-20.vu-thu` |
| Yen Dung | `VN-56.yen-dung` | `VN-54.yen-dung` |

### Corregido — municipios de Brasil en el estado equivocado

- **61 de los 5.570 municipios de Brasil cambian de estado**: 58 fronterizos
  estaban archivados en un vecino (Rifaina, de São Paulo, estaba en Minas
  Gerais), y Raposa, Bombinhas y Fernando de Noronha en ninguno. Los estados son
  ahora los del registro oficial del IBGE.
- En esos 61 cambian el archivo de parte, `adm1ISO`, `parentISO`, `parentID` y
  el `id` de la feature; los nombres y la geometría, no. **Si guardas alguno de
  estos ids, actualízalo** con la tabla de abajo, donde todos empiezan por
  `BRA:ADM2:`. Ningún id pasa a designar otro lugar.
- `BRA/ADM2/unassigned.geojson` desaparece: ya no le queda nada que contener.
- `parent_fixes.json` registra las correcciones y `wgj finalize` las aplica, así
  que una reconstrucción las conserva.

| Municipio | Id antiguo | Id nuevo |
|---|---|---|
| Amparo | `BR-PE.amparo` | `BR-PB.amparo` |
| Antônio Prado de Minas | `BR-RJ.antonio-prado-de-minas` | `BR-MG.antonio-prado-de-minas` |
| Araruna | `BR-RN.araruna` | `BR-PB.araruna` |
| Belém do Brejo do Cruz | `BR-RN.belem-do-brejo-do-cruz` | `BR-PB.belem-do-brejo-do-cruz` |
| Bom Jesus | `BR-CE.bom-jesus` | `BR-PB.bom-jesus` |
| Bom Jesus do Itabapoana | `BR-ES.bom-jesus-do-itabapoana` | `BR-RJ.bom-jesus-do-itabapoana` |
| Bom Sucesso | `BR-RN.bom-sucesso` | `BR-PB.bom-sucesso` |
| Bombinhas | `unassigned.bombinhas` | `BR-SC.bombinhas` |
| Brejinho | `BR-PB.brejinho` | `BR-PE.brejinho` |
| Brejo dos Santos | `BR-RN.brejo-dos-santos` | `BR-PB.brejo-dos-santos` |
| Caaporã | `BR-PE.caapora` | `BR-PB.caapora` |
| Cachoeira dos Índios | `BR-CE.cachoeira-dos-indios` | `BR-PB.cachoeira-dos-indios` |
| Camutanga | `BR-PB.camutanga` | `BR-PE.camutanga` |
| Casinhas | `BR-PB.casinhas` | `BR-PE.casinhas` |
| Comendador Levy Gasparian | `BR-MG.comendador-levy-gasparian` | `BR-RJ.comendador-levy-gasparian` |
| Cássia dos Coqueiros | `BR-MG.cassia-dos-coqueiros` | `BR-SP.cassia-dos-coqueiros` |
| Doutor Severiano | `BR-CE.doutor-severiano` | `BR-RN.doutor-severiano` |
| Encanto | `BR-CE.encanto` | `BR-RN.encanto` |
| Fernando de Noronha | `unassigned.fernando-de-noronha` | `BR-PE.fernando-de-noronha` |
| Frei Martinho | `BR-RN.frei-martinho` | `BR-PB.frei-martinho` |
| Ilha Grande | `BR-MA.ilha-grande` | `BR-PI.ilha-grande` |
| Itapoá | `BR-PR.itapoa` | `BR-SC.itapoa` |
| Jardim de Piranhas | `BR-PB.jardim-de-piranhas` | `BR-RN.jardim-de-piranhas` |
| Jaçanã | `BR-PB.jacana` | `BR-RN.jacana` |
| Jupiá | `BR-PR.jupia` | `BR-SC.jupia` |
| Lupionópolis | `BR-SP.lupionopolis` | `BR-PR.lupionopolis` |
| Macaparana | `BR-PB.macaparana` | `BR-PE.macaparana` |
| Madeiro | `BR-MA.madeiro` | `BR-PI.madeiro` |
| Mampituba | `BR-SC.mampituba` | `BR-RS.mampituba` |
| Marcelino Ramos | `BR-SC.marcelino-ramos` | `BR-RS.marcelino-ramos` |
| Mataraca | `BR-RN.mataraca` | `BR-PB.mataraca` |
| Minador do Negrão | `BR-PE.minador-do-negrao` | `BR-AL.minador-do-negrao` |
| Orobó | `BR-PB.orobo` | `BR-PE.orobo` |
| Ouro Velho | `BR-PE.ouro-velho` | `BR-PB.ouro-velho` |
| Pedra Bela | `BR-MG.pedra-bela` | `BR-SP.pedra-bela` |
| Poço Dantas | `BR-RN.poco-dantas` | `BR-PB.poco-dantas` |
| Quixaba | `BR-PB.quixaba` | `BR-PE.quixaba` |
| Raposa | `unassigned.raposa` | `BR-MA.raposa` |
| Rifaina | `BR-MG.rifaina` | `BR-SP.rifaina` |
| Rio dos Índios | `BR-SC.rio-dos-indios` | `BR-RS.rio-dos-indios` |
| Rodolfo Fernandes | `BR-CE.rodolfo-fernandes` | `BR-RN.rodolfo-fernandes` |
| Santa Cruz da Baixa Verde | `BR-PB.santa-cruz-da-baixa-verde` | `BR-PE.santa-cruz-da-baixa-verde` |
| Santa Terezinha | `BR-PB.santa-terezinha` | `BR-PE.santa-terezinha` |
| Santana do Mundaú | `BR-PE.santana-do-mundau` | `BR-AL.santana-do-mundau` |
| Santo Antônio da Alegria | `BR-MG.santo-antonio-da-alegria` | `BR-SP.santo-antonio-da-alegria` |
| Santo Antônio do Jardim | `BR-MG.santo-antonio-do-jardim` | `BR-SP.santo-antonio-do-jardim` |
| Solidão | `BR-PB.solidao` | `BR-PE.solidao` |
| São Brás | `BR-SE.sao-bras` | `BR-AL.sao-bras` |
| São Francisco do Oeste | `BR-CE.sao-francisco-do-oeste` | `BR-RN.sao-francisco-do-oeste` |
| São José da Laje | `BR-PE.sao-jose-da-laje` | `BR-AL.sao-jose-da-laje` |
| São Miguel | `BR-CE.sao-miguel` | `BR-RN.sao-miguel` |
| São Vicente Férrer | `BR-PB.sao-vicente-ferrer` | `BR-PE.sao-vicente-ferrer` |
| Tenório | `BR-RN.tenorio` | `BR-PB.tenorio` |
| Tibau | `BR-CE.tibau` | `BR-RN.tibau` |
| Torres | `BR-SC.torres` | `BR-RS.torres` |
| Venha-Ver | `BR-CE.venha-ver` | `BR-RN.venha-ver` |
| Vertente do Lério | `BR-PB.vertente-do-lerio` | `BR-PE.vertente-do-lerio` |
| Várzea | `BR-RN.varzea` | `BR-PB.varzea` |
| Zabelê | `BR-PE.zabele` | `BR-PB.zabele` |
| Águas da Prata | `BR-MG.aguas-da-prata` | `BR-SP.aguas-da-prata` |
| Águas de Lindóia | `BR-MG.aguas-de-lindoia` | `BR-SP.aguas-de-lindoia` |

### Añadido

- Cada página de país del catálogo tiene título, descripción e introducción
  propios, con los nombres locales de sus niveles («GeoJSON de Chile:
  regiones, provincias y comunas»), y una versión completa en español, notas
  incluidas.
- Cada página de país del catálogo describe sus archivos con marcado `Dataset`
  de schema.org, que lee Google Dataset Search.
- Un README nuevo: un mapa dibujado con los datos, enlaces de descarga de cada
  país y nivel por continente, y el texto en español en su propio
  `README.es.md`.
- `wgj readme` escribe las tablas de países de los README a partir de
  `data/index.json` (el CI las comprueba con `--check`), y `wgj hero` dibuja su
  imagen de cabecera.

### Corregido

- Los mapas de las páginas del catálogo en español no cargaban: pedían unas
  previews que solo se publican junto a las páginas en inglés.
- La navegación del catálogo ignoraba el orden y las etiquetas generadas, así
  que las regiones se leían «South eastern asia». Ahora los usa, en los dos
  idiomas.
- La documentación presentaba los paquetes de JavaScript como publicados en
  npm. Aún no lo están, y las páginas ahora lo dicen.

### Cambiado

- El repositorio es ahora `andresgmg/world-geojson`, todo en minúsculas.
  GitHub y `raw.githubusercontent.com` no distinguen mayúsculas, así que los
  enlaces existentes ahí siguen funcionando. El sitio de documentación pasó a
  `https://andresgmg.github.io/world-geojson/`, y con él el `$id` de los JSON
  Schemas: actualiza cualquier URL de esquema que uses.

## [1.4.0] — 2026-12-02

### Añadido — niveles intermedios

- **30 datasets, 2.197 features en 28 territorios**: los niveles entre ADM1 y
  el tier municipal, donde geoBoundaries los tiene con licencia permisiva. Los
  96 départements (ADM2) y 320 arrondissements (ADM3) de Francia, las 20
  regiones (ADM2) y 107 provincias (ADM3) de Italia, y el segundo nivel de
  Bangladés, Bolivia, Bosnia y Herzegovina, Burkina Faso, Camboya, Camerún,
  Canadá, la República Centroafricana, Comoras, Chequia, Alemania, Grecia,
  Guinea, Madagascar, Malí, Myanmar, Níger, Papúa Nueva Guinea, Perú,
  Filipinas, Seychelles y Sudáfrica, más las 48 wilayas de Argelia; los
  distritos (ADM3) de Bélgica, Martinica y Reunión. El repositorio llega a 499
  datasets y 99.381 features.
- Un archivo por nivel para todo el país, nunca partido. Cada feature apunta a
  su ADM1 (`adm1ISO`, `parentISO`, `parentID`); un departamento de Camerún no
  solapa con ninguna región y queda `unassigned`. Las features municipales no
  cambian y mantienen ADM1 como padre.
- Fuera por su licencia (ODbL, CC BY-SA o poco clara): los cantones de
  Francia, las provincias de España y los niveles intermedios de Austria,
  Suiza, Polonia, Hungría, Eslovaquia, Finlandia, Bélgica (ADM2), Luxemburgo,
  Haití, Etiopía y Sri Lanka.

### Añadido — pipeline

- **Niveles intermedios.** `countries.json` acepta un mapa `intermediate_levels`
  (nivel → término local) para los niveles entre ADM1 y el tier municipal.
  `wgj fetch` y `wgj build` los incluyen; `wgj build --intermediate` construye
  solo esos contra el ADM1 commiteado, sin tocar ningún otro archivo. Cada uno
  es un archivo para todo el país cuyas features apuntan a su ADM1; el tier
  municipal mantiene ADM1 como padre. `index.json` publica sus términos como
  `terms.adm2`/`adm3`/`adm4`.

## [1.3.0] — 2026-12-02

### Añadido — Oceanía

- **26 territorios, 46 datasets, 1.391 features**, con lo que el
  repositorio llega a 243 territorios, 469 datasets y 97.184 features: todas
  las regiones M49 de la ONU. Seis territorios tienen ambos niveles; Niue y
  Nauru solo el primero; seis nivel municipal sin ADM1 encima; doce solo el
  contorno. La Isla de Navidad, las Islas Cocos (Keeling) y Tokelau no
  publican nada.
- Fiyi, Kiribati, Nueva Zelanda y las Islas Ultramarinas Menores de EE. UU.
  cruzan el antimeridiano; el origen ya los entrega cortados en los 180°.
- `name_fixes.json` repara diez nombres de Nueva Zelanda con doble
  codificación (`Ōtorohanga`, `Kaipātiki`…).

### Corregido — pipeline

- `wgj build` ya no deja un directorio vacío para un territorio del que no
  produjo nada (Tokelau), que `wgj manifest` convertía en un manifiesto
  inválido.

### Añadido — Asia

- **51 territorios, 106 datasets, 12.399 features**, con lo que el
  repositorio llega a 217 territorios, 423 datasets y 95.793 features. Mismas
  fuentes y mismo commit fijado de geoBoundaries. Veinte territorios tienen
  ambos niveles; India y Turkmenistán solo el primero; los municipios de Catar
  son su primer nivel; doce tienen nivel municipal sin ADM1 encima; dieciséis
  solo el contorno.
- **Chipre** es la unión de Chipre, Chipre del Norte y la zona de
  amortiguación de la ONU de Natural Earth, y **Kazajistán** incluye Baikonur
  (`NE_MERGE`). Taiwán es `TWN`. Cachemira, Palestina, los Altos del Golán,
  Abjasia, Osetia del Sur y el mar de China Meridional siguen la vista por
  defecto de Natural Earth; todos son casos nuevos en
  [Fronteras disputadas](disputed-boundaries.md).
- `SG-ODL-1.0`, la Singapore Open Data Licence, entra en la lista permitida.
- `name_fixes.json` corrige valores `shapeName` del origen, como
  `shapeiso_fixes.json` corrige códigos: Guangdong y Ningxia en China, y la
  unidad sin nombre de Macao en el nivel de condado.

### Añadido — pipeline

- `wgj finalize` corta en los 180° los polígonos que cruzan el antimeridiano
  (`wgj.antimeridian`, Python puro), y `wgj validate` falla ante cualquier
  longitud fuera de −180…180. Ningún archivo publicado cambia: todos venían ya
  cortados. Prepara Oceanía (Fiyi, Kiribati, Tuvalu, las Chatham).

### Corregido — workflow de release

- Publicar `v1.2.0` falló después de construir los assets: `ls -la dist | head`
  con `pipefail` aborta el paso en cuanto hay más assets de los que `head` lee.
  Ahora el listado es completo.
- Una release fallida o prematura se puede volver a publicar: lanza el workflow
  en `main` con la etiqueta. Los datos salen de la etiqueta; los pasos y las
  notas, de `main`, así que una sección del changelog escrita después de la
  etiqueta llega a las notas.

## [1.2.0] — 2026-10-22

### Añadido — África

- **60 territorios, 125 datasets, 7.934 features**, con lo que el repositorio
  llega a 166 territorios, 317 datasets y 83.394 features. Las mismas fuentes
  y el mismo commit fijado de geoBoundaries; no se añadió ninguna licencia a la
  lista blanca.
- Veinte países tienen ambos niveles; Camerún, Etiopía, Kenia, Libia y Namibia
  solo el primer nivel; veintidós un tier municipal sin ADM1 por encima, entre
  ellos Reunión y Mayotte sin contorno (Natural Earth las dibuja dentro de
  Francia); trece solo el contorno.
- **Somalia** es la unión de Somalia y Somalilandia de Natural Earth en un solo
  contorno (`NE_MERGE`), coherente con ISO 3166 y con los distritos de
  geoBoundaries. El **Sáhara Occidental** sigue la vista por defecto de Natural
  Earth. Ambos, con Abyei, Halaib, Ilemi, Chagos, las Islas Dispersas y
  Mayotte, son casos nuevos en [Fronteras disputadas](disputed-boundaries.md).
- Códigos ISO 3166-2 de primer nivel corregidos en `shapeiso_fixes.json` para
  Costa de Marfil (ninguno en origen), Sudáfrica, Zimbabue, la República
  Centroafricana, Benín, Gambia y Sudán. Cuando una corrección vacía un código,
  la unión municipal usa ahora el nombre de la unidad en vez de dejar a sus
  hijos sin asignar.

**Qué no entra, y por qué.** Veintinueve países no tienen aquí primer nivel y
once no tienen tier municipal, porque geoBoundaries los publica bajo ODbL o
CC-BY-SA. Las circunscripciones de Namibia se dejan fuera porque siete llevan
un nombre equivocado. Ver la [Hoja de ruta](roadmap.md).

**Rarezas de las fuentes que conviene conocer.** Muchos niveles son anteriores
a una reforma (Burundi, Angola, Burkina Faso, Malí, la República
Centroafricana, Etiopía, Sierra Leona, Namibia); esos países se publican como
`review`. Egipto tiene catorce unidades llamadas "Zemam Out" y dos llamadas
"Suhag" junto a otra llamada "Suhag-2" (fijada en `id_overrides.json`). Las
1.579 comunas de Madagascar no tienen primer nivel por encima, así que 150
comparten nombre y llevan un sufijo numérico en su `id`.

### Corregido — build de JavaScript

- Los builds CommonJS vuelven a usar `"moduleResolution": "Node10"`: TypeScript
  5.9, al que están fijados los workspaces, rechaza `Bundler` con
  `"module": "CommonJS"`, y `npm run build` fallaba en `main`.

### Corregido — pipeline

- Un país cuyo primer `wgj build` falla ya no deja un directorio a medio
  construir, que `--skip-existing` tomaba por terminado.

### Cambiado

- Los clientes `geoworld` (Python y JavaScript) usan por defecto los datos
  `1.1.0`. Llega con las próximas etiquetas `python-v*` y `js-v*`; hasta
  entonces, pasa `version="1.1.0"` / `{ version: "1.1.0" }` para leer Europa.

## [1.1.0] — 2026-10-21

### Añadido — Europa

- **51 territorios, 97 datasets, 59.265 features**, con lo que el repositorio
  llega a 106 territorios, 192 datasets y 75.460 features. Las mismas fuentes
  que en América: contornos de Natural Earth, primer nivel y tier municipal de
  geoBoundaries `gbOpen`, solo con licencias permisivas.
- Diecisiete países tienen ambos niveles (Bélgica, Bulgaria, Bosnia y
  Herzegovina, Bielorrusia, Alemania, Dinamarca, España, Francia, el Reino
  Unido, Grecia, Irlanda, Italia, Macedonia del Norte, los Países Bajos,
  Noruega, Rumanía, Suecia); ocho solo el primer nivel; Islandia, Luxemburgo,
  Portugal y Ucrania un tier municipal sin ADM1 por encima; veintidós solo el
  contorno.
- **Kosovo** se publica como `XKX`, un código de usuario, a partir de la
  unidad `KOS` de Natural Earth, con la disputa explicada en su manifiesto.
  Crimea, Gibraltar y Kosovo son casos nuevos en
  [Fronteras disputadas](disputed-boundaries.md).
- **Tres licencias que solo exigen atribución** en la lista blanca:
  `OGL-UK-3.0` (Reino Unido), `DL-DE-BY-2.0` (Alemania) y `ODC-By-1.0` (las
  comunas de Francia). ODbL sigue fuera; la comprobación de copyleft ya no
  confunde Open Data Commons Attribution con ella.
- **ADM5** entra en el contrato de datos (schemas, los dos clientes
  `geoworld`, el pipeline) para las 35.010 comunas de Francia, publicadas como
  13 partes por región más `unassigned` — las 129 comunas de ultramar — y sin
  archivo combinado.
- El primer nivel de España y de Bélgica toma sus códigos ISO 3166-2 de
  `shapeiso_fixes.json`: en origen, todas las unidades españolas llevan `ESP`
  y las belgas códigos de región de tres letras.

**Qué no entra, y por qué.** Diecinueve países no tienen aquí primer nivel y
diecisiete no tienen tier municipal, porque geoBoundaries los publica bajo
ODbL, CC-BY-SA o la licencia propia de swisstopo. Svalbard y Jan Mayen no
publica nada: Natural Earth dibuja ambos dentro de Noruega. Los niveles
intermedios (départements de Francia, regiones y provincias de Italia,
regiones administrativas de Alemania) aún no se construyen. Ver la
[Hoja de ruta](roadmap.md).

**Rarezas de las fuentes que conviene conocer.** Los distritos costeros y
lacustres de Alemania vienen como un polígono de tierra y otro de agua con el
mismo nombre; se fusionan (`dissolve_by_name` en `countries.json`) y quedan 401
distritos. Los metadatos de Hungría cuentan 20 unidades de primer nivel y el
archivo trae 19: Budapest está dibujada dentro del condado de Pest. El ADM1 de
Italia son las cinco macrorregiones NUTS 1. Varios tiers municipales son
anteriores a una reforma (Bélgica 2018, Noruega 2013, Ucrania 2006) — esos
países se publican como `review`.

### Cambiado — pipeline

- geoBoundaries se lee desde un commit fijado de su repositorio
  (`wmgeolab/geoBoundaries@5c25134`) en vez de su API: el catálogo desde
  `releaseData/geoBoundariesOpen-meta.csv` y los archivos por las URLs de
  medios de Git LFS. Una reconstrucción descarga los mismos bytes; pasar a una
  release más reciente es cambiar una línea, `GB_REF`.
- Un nivel demasiado denso para un preview de 2 MB incluso con la
  simplificación más gruesa se publica ahora sin él (España ADM3, Francia ADM5,
  Italia ADM4) y `wgj validate` avisa, en vez de detener el build.
- Un `shapeISO` de primer nivel igual al código del país ya no se usa como
  clave de partición.

### Añadido — adaptadores para frameworks

- **`geoworld-maplibre`** (`packages/js/geoworld-maplibre`, npm):
  `addBoundaries(map, client, iso3, level, { part?, preview?, fill?, line?,
  before?, fit? })` añade un nivel como source GeoJSON más capas de relleno y
  línea y devuelve un handle con `remove()`; `sourceSpec`, `collection`,
  `fitToBounds`, `whenStyleReady`, `setFeatureState` y `clearFeatureState`.
  Los datos del source llevan `properties.id` con `promoteId: "id"`, así que
  el feature state de MapLibre funciona con los ids estables de World GeoJSON.
- **`geoworld-leaflet`** (`packages/js/geoworld-leaflet`, npm):
  `withLeaflet(L)` → `bounds`, `boundaries` y `addBoundaries` (un
  `L.GeoJSON` con `fit` desde el bbox del índice); `layerById`,
  `toLatLngBounds`, `collection`. Leaflet se recibe por parámetro, nunca se
  importa.
- **`geoworld-react`** (`packages/js/geoworld-react`, npm): `GeoWorldProvider`
  y `useIndex`, `useCountries`, `useCountry`, `useBoundaries`, `useFeature`,
  `useChildren`, `useResource`, sobre un pequeño store por clave
  (`createStore`, `keys`) que deduplica cargas y renderiza los datos cacheados
  en el primer paso.
- Los tres tienen cero dependencias en runtime (`geoworld` y el framework son
  peers), publican ESM, CommonJS y tipos, y se prueban con `node:test` contra
  dobles. `examples/` tiene una página por adaptador (`just examples`).
- Los paquetes JavaScript comparten ahora una versión (`0.2.0`); la etiqueta
  `js-vX.Y.Z` publica los cuatro, saltando los que ya estén en el registro.
- Documentación: [MapLibre](../libraries/maplibre.md),
  [Leaflet](../libraries/leaflet.md), [React](../libraries/react.md).

### Añadido — incorporación

- Formularios de issue en `.github/ISSUE_TEMPLATE/`: **País o territorio
  nuevo** (fuente, licencia SPDX de la allow-list, dónde consta la licencia,
  niveles, vigencia), **Problema de datos** (ruta del dataset, `id` de la
  feature, versión de datos, tipo de problema, evidencia) y **Bug de
  biblioteca** (paquete, versión, runtime, reproducción). Los issues en
  blanco están desactivados.
- Una plantilla de pull request con las comprobaciones que ejecuta CI, y
  `CODEOWNERS` para que las solicitudes de revisión lleguen al mantenedor.

### Eliminado

- Los shims de compatibilidad `scripts/*.py` que quedaron desde que el
  pipeline se convirtió en paquete (`build_data.py`, `build_index.py`,
  `build_manifest.py`, `fetch_sources.py`, `finalize_geojson.py`,
  `gen_catalog.py`, `validate_data.py`). `wgj <comando>` es el único punto de
  entrada; el hook de MkDocs es `pipeline/mkdocs_hook.py`.

### Cambiado

- `geoworld` (npm) pasa a 0.2.0 sin cambios de API, para avanzar en bloque
  con los adaptadores. El `package.json` raíz exige ahora Node ≥ 20, como ya
  hacían los paquetes.

### Añadido — bibliotecas cliente

- **`geoworld` para Python** (`packages/python/geoworld`, PyPI): un cliente
  ligero sin dependencias. `GeoWorld("1.0.0")` lee `data/index.json` de una
  release de datos fijada, descarga archivos bajo demanda, los cachea en el
  directorio de caché de la plataforma y verifica cada `sha256` contra el
  índice; `get`, `get_part`, `iter_parts`, `preview`, `find`, `parent`,
  `children`, `search`, `url`, `bbox` y, con el extra `geopandas`,
  `to_geopandas`.
- **`geoworld` para JavaScript/TypeScript** (`packages/js/geoworld`, npm): la
  misma API, `async`, ESM y CommonJS, sin dependencias, sobre `fetch` y Web
  Crypto (Node ≥ 20, navegadores). `geoworld/node` añade una caché en disco
  con la misma disposición que la del cliente Python.
- `fixtures/expected/fixtures.json`: un golden que ambos clientes deben
  reproducir byte a byte, comprobado en CI, para que no puedan divergir.
- Workflows `publish-python.yml` (etiqueta `python-vX.Y.Z`, trusted
  publishing en PyPI) y `publish-js.yml` (etiqueta `js-vX.Y.Z`, npm con
  procedencia), y un job `js-client` en `ci.yml` (Node 20 y 22).
- Documentación: [Bibliotecas cliente](../libraries/index.md),
  [Python](../libraries/python.md), [JavaScript](../libraries/javascript.md).

### Añadido — paquete del pipeline

- **El comando `wgj`.** El pipeline es ahora un paquete Python instalable,
  `wgj` bajo `pipeline/` — `pip install -r requirements-dev.txt`, o
  `pip install -e ./pipeline[pipeline]` a secas — con un subcomando por paso:
  `wgj fetch`, `wgj build`, `wgj finalize`, `wgj previews`, `wgj manifest`,
  `wgj index` y `wgj validate`, cada uno con `--help`; `python -m wgj` es lo
  mismo. Documentado en [Pipeline de datos](../contributing/pipeline.md).
- `wgj all CHL`: build → previews → manifiesto → índice → validación para los
  países indicados, deteniéndose en el primer fallo.
- `fixtures/data/`: tres territorios pequeños — Aruba, Barbados y una
  República Dominicana reducida — con su `index.json`. La suite de tests
  corre sobre ellos (`pytest` desde la raíz del repositorio, sin necesidad de
  un checkout de los datos; `WGJ_DATA=<dir>` apunta el paquete a otro árbol),
  y las bibliotecas cliente los usarán más adelante.

### Cambiado

- `scripts/*.py` son ahora shims de compatibilidad de diez líneas que llaman
  al paquete. Se quedan durante una release y se retiran en la Fase 4 de la
  [Hoja de ruta](roadmap.md); a partir de ahora escribe `wgj`.
- `scripts/make_previews.mjs` se elimina: `wgj previews` (Python) genera los
  previews, ejecutando mapshaper vía Node como antes, y `npm run previews`
  ahora lo invoca.
- Los registros se mudan al paquete: `pipeline/src/wgj/tables/` contiene
  `countries.json`, `shapeiso_fixes.json`, `id_overrides.json` e
  `iso3166_2.json`, antes bajo `scripts/`.
- El hook de MkDocs para el catálogo es `pipeline/mkdocs_hook.py`, que
  reexporta `wgj.catalog`; construir la documentación no necesita nada más
  que `requirements-docs.txt`.
- **Todos los previews se regeneraron una vez con el port a Python.** Los
  bytes cambiaron; la geometría, las propiedades y los ids son idénticos, así
  que un mapa dibujado desde un preview sigue uniéndose a los datos completos.
  Los `preview_bytes` de los manifiestos y `data/index.json` lo reflejan. Un
  cambio de datos de nivel patch: nada cambió en ningún archivo a resolución
  completa.
- CI: el workflow de datos ejecuta `wgj validate --checksums`,
  `wgj finalize --check data/earth/*/`, `wgj index --check` y una
  regeneración con `wgj manifest data/earth/*/` que no debe dejar
  diferencias; el workflow de código ejecuta ruff, mypy y pytest sobre los
  fixtures, y después regenera los previews de ABW, BRB y DOM con
  `wgj previews` y falla ante cualquier diferencia.

### Eliminado

- El sitio de documentación ya no muestra sellos de "última actualización"
  ni genera tarjetas de previsualización social (Open Graph). Entre ambos
  costaban GitPython, Cairo, Pillow, un paso `apt` y un clon con historial
  completo en cada build; la cadena de docs baja de 46 a unos 30 paquetes y
  CI usa un clon superficial.

## [1.0.0] — 2026-09-24

La primera release etiquetada, cortada desde `main` en cuanto se mergee el
contrato de datos. Todo lo de esta sección va en ella: el contrato, la higiene
de ingeniería, América, el pipeline y el sitio de documentación.

### Añadido — contrato de datos v1

- **Un `id` de Feature estable en cada una de las 16.195 features**,
  `{ISO3}:{LEVEL}:{clave}`, único en todo el repositorio: el `shapeISO` real
  cuando existe (`CHL:ADM3:01402`, `USA:ADM1:US-SD`), y si no una clave
  basada en el nombre (`USA:ADM2:US-SD.davison`, `COL:ADM2:san-rafael`), con
  un sufijo numérico determinista ante colisiones de nombre. Las claves
  manuales se pueden fijar en `scripts/id_overrides.json` (vacío hoy).
- **Campos de jerarquía allí donde aplican**: `adm1ISO` en cada feature por
  debajo de ADM1 cuando el país lo tiene, archivos combinados incluidos
  (13.181 features); `parentISO` y `parentID` — el `id` del padre — en cada
  feature con un nivel padre publicado (16.063 features), en todos los países
  y no solo en Chile.
- **`data/index.json`**, el índice global: cada territorio y dataset en un
  único archivo de 340 KB (39 KB con gzip), manifiestos incrustados tal cual,
  sin marca de tiempo, así que es determinista byte a byte. Generado por
  `scripts/build_index.py`.
- **JSON Schemas** en `schemas/` (borrador 2020-12) para el manifiesto, el
  índice, una feature, sus propiedades y el registro de países, publicados en
  `https://andresgmg.github.io/world-geojson/schemas/`. La lista blanca de
  licencias es ahora el enum `license` del esquema del manifiesto, y
  `fetch_sources.py` mapea el texto de licencia de origen a los mismos ids.
- **`scripts/finalize_geojson.py`**, el paso del pipeline que escribe los
  ids, la jerarquía, las correcciones de `shapeISO`, el bbox y el formato
  canónico de archivo (una feature por línea, compacto, 6 decimales; no
  cambia nada al reejecutarse). `build_data.py` lo ejecuta él mismo;
  `--check` verifica los datos commiteados en el CI.
- **Workflow de release**: subir una etiqueta `vX.Y.Z` publica una GitHub
  Release con `world-geojson-vX.Y.Z-{ISO3}.zip` por territorio,
  `world-geojson-vX.Y.Z-all.zip`, `index.json` y `SHA256SUMS`, con la sección
  correspondiente de este registro como notas.
- `CITATION.cff` en la raíz del repositorio.
- `build_data.py --resplit`, que vuelve a derivar los padres y las partes
  partidas desde los archivos commiteados tras una corrección de `shapeISO`,
  sin reconstruir desde la fuente.
- Mejoras de validación en `validate_data.py`: validación con JSON Schema de
  cada manifiesto, del índice, del registro y de cada feature de cada archivo
  a resolución completa; ids de feature únicos por archivo; cada `parentID`
  resuelve; el `bbox` del archivo es igual a las coordenadas; los recuentos
  de features del manifiesto coinciden con los archivos; `--checksums`
  recalcula el hash de cada archivo. El CI ejecuta además
  `finalize_geojson.py --check` y `build_index.py --check`.

### Cambiado — rompedor respecto al `main` 0.x sin publicar

No existía ninguna etiqueta, así que nada estaba fijado; aun así, el código
escrito contra `main` debe saber:

- `shapeISO` ya no lleva el id opaco de geoBoundaries donde la fuente no
  tiene código. Es `""` en 15.364 features de 22 datasets municipales
  (14.797 de ADM2, 501 de ADM3, las 66 de ADM4); `src_shape_id` conserva el
  id de origen.
- Tres códigos de origen corregidos desde `scripts/shapeiso_fixes.json` —
  Dakota del Sur `SU-SD` → `US-SD`, Ciudad de México `MX-MEX` → `MX-CMX`,
  Cotopaxi `EC-H` → `EC-X` — y los códigos ADM2 de Belice vaciados, ya que
  repetían el del distrito. `shapeISO` es ahora único dentro de cada nivel
  donde no está vacío.
- Las partes partidas siguen los códigos corregidos: `USA/ADM2/SU-SD.geojson`
  es ahora `US-SD.geojson` (66 condados); `MEX/ADM2/MX-CMX.geojson`
  (16 alcaldías) y `ECU/ADM2/EC-X.geojson` (7 cantones) son nuevos, y
  `MX-MEX.geojson` (ahora 125 municipios) y `EC-H.geojson` (ahora 10
  cantones) se redujeron en consecuencia.
- Cada archivo a resolución completa y cada preview se reescribió en el
  formato canónico, así que cambiaron los `bytes` y el `sha256` de cada
  archivo, y cada manifiesto. La geometría no cambia.

### Corregido — contrato de datos v1

- El `bbox` de 13 archivos era la extensión previa a la simplificación; ahora
  es igual a las coordenadas en cada archivo, y el CI lo comprueba.
- Los previews llevan ahora el `id` de feature, así que un mapa dibujado desde
  un preview se une a los datos completos.

### Añadido — higiene de ingeniería

- `pyproject.toml` con configuración de `ruff`, `mypy` y `pytest`, y una suite
  `tests/` para los scripts del pipeline.
- `justfile`, `.pre-commit-config.yaml` y `.editorconfig`.
- Workflow de CI `ci.yml` que ejecuta lint y tests en cada pull request;
  `validate-data` corre ahora también en los push a `main`.

### Corregido — pipeline y sitio

- El sitio de documentación perdió sus mapas de preview: el sparse checkout del
  workflow de docs excluía los archivos de `preview/` desde los que se sirven.
- `fetch_sources.py` descargaba el archivo de 297 MB de Chile para cualquier
  alcance, no solo cuando se pedía Chile, y lo extraía incluso con `--dry-run`.
- `build_data.py` salía con código 0 tras fallos.
- `validate_data.py --help` ejecutaba la validación completa en vez de mostrar
  la ayuda, y comprobaba las propiedades obligatorias solo en la primera feature
  de cada archivo; ahora comprueba todas.
- `gen_catalog.py` no detectaba un preview cambiado cuando el archivo nuevo
  tenía el mismo tamaño que el anterior.
- `make_previews.mjs` procesaba sus entradas en el orden del sistema de
  archivos, así que la salida no era reproducible entre plataformas.

### Documentación

- Todas las páginas de Referencia y Acerca de alineadas con los datos tal como
  se publican: el conjunto de propiedades realmente presente (`src_shape_id`,
  dónde existen `adm1ISO` y `parentISO`; `shapeID` y `shapeNameEn` nunca
  existieron), los campos reales del manifiesto, las reglas de partición y los
  territorios sin partir, los cuatro niveles de Chile, los problemas conocidos
  de `shapeISO` y la hoja de ruta hacia plataforma.

### Añadido — América

- **55 territorios, 95 datasets, 16.195 features.** Contornos de país desde
  Natural Earth 10m (dominio público); divisiones de primer nivel y municipales
  desde geoBoundaries `gbOpen`, solo con licencias permisivas; Chile desde IDE
  Chile.
- Los niveles municipales van partidos por su padre de primer nivel. El padre se
  deriva mediante unión espacial por mayor solapamiento, porque geoBoundaries no
  lleva referencia al padre y con frecuencia entrega un `shapeISO` vacío.
- Cada dataset registra su propia licencia, proveedor aguas arriba y añada. Una
  licencia a nivel de país sería una afirmación falsa: el contorno de Brasil es
  dominio público, sus estados CC BY 2.5 y sus municipios CC BY 3.0 IGO.
- mapshaper queda fijado en `package.json` e instalado localmente, en vez de
  resolverse por `npx` en cada llamada.

**Qué no entra, y por qué.** Quince países no tienen divisiones de primer nivel
porque su ADM1 en geoBoundaries es ODbL o CC-BY-SA. Bonaire/San Eustaquio y Saba
y la Isla Bouvet no publican nada. Los ADM2 de Jamaica y Santa Lucía se dejaron
fuera por parecer mal asignados — 827 unidades frente a 14 parroquias, 547
frente a 10 distritos. Ver la [Hoja de ruta](roadmap.md).

**Rarezas de las fuentes que conviene conocer.** El metadato `admUnitCount` de
geoBoundaries no concuerda con los archivos que sirve en varios casos (Surinam
declara 62 unidades ADM2 y entrega 58); los conteos aquí son lo que los archivos
contienen realmente. El ADM1 de Argentina omite la Ciudad Autónoma de Buenos
Aires, así que sus 8 comunas no solapan con ninguna provincia y se conservan en
una parte `unassigned` en lugar de descartarse. Ecuador y Perú entregan cada uno
un ADM1 cuyo `shapeISO` contiene un asterisco.

### Añadido — pipeline de datos y Chile

- **Chile en `data/earth/CHL/`**, desde la *División Política Administrativa*
  2023 de IDE Chile bajo CC BY: 16 regiones, 56 provincias y 345 comunas. El
  nivel provincial no tenía fuente con licencia abierta hasta ahora.
- El nivel municipal va **partido por región** en 16 archivos para que ninguno
  sea inmanejable, más un archivo de país completo cuando cabe bajo el techo del
  CDN.
- Pipeline de ingesta: `fetch_sources.py`, `build_data.py`,
  `build_manifest.py`, `make_previews.mjs`, y un `scripts/countries.json` curado
  que registra qué nivel ADM es el tier municipal de cada país.
- Toda la geometría simplificada a una **tolerancia de 100 m sobre el terreno**,
  registrada por dataset en el manifiesto. Una distancia y no un porcentaje,
  para que todo el repositorio comparta una única resolución real.
- `validate-data.yml` — compara los manifiestos con una regeneración limpia,
  verifica que las partes sumen el total del nivel, aplica los presupuestos de
  tamaño y rechaza cualquier `source.license` fuera de la lista blanca
  permisiva.
- Mapas de preview interactivos, servidos desde el propio sitio para que
  funcionen con `mkdocs serve` y durante la revisión del PR, sin depender de la
  propagación del CDN.

### Cambiado

- **La fuente de Chile pasa de BCN a la DPA 2023 de IDE Chile.** geoBoundaries
  se evaluó y se descartó para Chile: su ADM2 es OpenStreetMap bajo ODbL y sus
  comunas son de 2020.
- **geoBoundaries deja de describirse como fuente CC BY 4.0.** `gbOpen` es un
  contenedor de licencias por archivo y el 33% de sus entradas de América son
  copyleft. `contributing/sources.md` estaba equivocada y se ha corregido.
- Natural Earth pasa a ser la fuente designada para los contornos de país.

### Obsoleto

- `regiones.geojson`, `comunas.geojson` y sus duplicados `.json` se mantienen en
  la raíz del repositorio, sin cambios, durante una versión mayor completa. No
  son equivalentes byte a byte a sus reemplazos — cambian fuente, esquema y
  resolución.

### Añadido — sitio de documentación

- Sitio de documentación construido con MkDocs y Material for MkDocs,
  desplegado en GitHub Pages.
- Convenciones escritas para estructura del repositorio, niveles
  administrativos, esquema de propiedades, sistemas de referencia de
  coordenadas y cuerpos planetarios.
- Lista de fuentes aprobadas y política de licencias, incluida la exclusión
  explícita de GADM y el problema de share-alike con OpenStreetMap.
- Política de fronteras disputadas.
- Código de conducta.
- Generador de catálogo (`scripts/gen_catalog.py`) que produce páginas de
  dataset desde los `manifest.json`.
- Workflow de CI que construye el sitio con `--strict` en los pull requests y
  despliega a GitHub Pages en `main`.

### Corregido

- `.gitattributes` ahora fija `*.geojson` a finales de línea LF. Antes,
  `* text=auto` provocaba conversión a CRLF al hacer checkout en Windows,
  dejando el archivo del working tree 1,8 MB más grande que el blob almacenado
  y produciendo checksums que no podían coincidir con el CI de Linux ni con
  `raw.githubusercontent.com`.

### Previsto — rompedor

Los archivos heredados de la raíz se retiran en la próxima versión mayor. Ver
[Versionado y estabilidad](versioning.md#los-archivos-heredados-de-la-raiz).

---

## [0.2.0] — 2023

### Añadido

- `comunas.geojson` — 343 comunas de Chile.
- `comunas.json` — duplicado byte a byte.

## [0.1.0] — 2023

### Añadido

- `regiones.geojson` — 16 regiones de Chile.
- `regiones.json` — duplicado byte a byte.
- Licencia MIT.

Fuente de ambos: Biblioteca del Congreso Nacional de Chile (BCN) / IDE Chile.

--8<-- "abbreviations.md"
