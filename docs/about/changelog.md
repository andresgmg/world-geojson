# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/) as adapted for
data in [Versioning & stability](versioning.md).

## Unreleased

### Fixed

- The documentation gave jsDelivr's limit per repository as 150 MB, which is
  the one for npm packages. For GitHub repositories it is 50 MB.
- Publishing several data releases at once no longer lets an older one take
  the "Latest" mark on GitHub.
- `geoworld` (npm): TypeScript projects on the legacy `node10` module
  resolution could not find the types of `geoworld/node`.

### Changed

- **`geoworld` 0.2.0 for Python** (tag `python-v0.2.0`) defaults to data
  `1.5.0`, and its `Terms` type lists `adm3` and `adm4`. `geoworld` 0.1.0
  defaults to data `1.3.0`: pass `version="1.5.0"` to read the intermediate
  levels and the corrections of 1.5.0 with it.
- **The JavaScript packages**, `geoworld` and its adapters for Leaflet,
  MapLibre and React, default to data `1.5.0` in their first version for npm,
  `0.2.0`.
- `publish-js.yml` publishes to npm through trusted publishing, with Node 24
  and no stored token. The first version of each package is published by
  hand, because npm needs a package to exist before it trusts a workflow. CI
  tests the JavaScript packages on Node 24 too.
- More keywords in the npm and PyPI packages, so a search for states,
  provinces or municipalities finds them.

## [1.5.0] — 2026-12-24

Corrections to 21 countries: units filed under the wrong parent, first-level
outlines redrawn and names fixed. **224 units change parent and `id`, ten
districts of Nepal change name and `id`, and the first level of eight countries
goes from public domain to requiring attribution.** The files of the other 222
territories are identical to 1.4.0's.

### Fixed — Argentina's provinces

- **ADM1 now has Entre Ríos (`ARG:ADM1:AR-E`), and with it the 24
  jurisdictions.** The source had drawn it as part of Buenos Aires, and the
  Autonomous City over the suburbs to its west.
- **All 24 outlines are now drawn from the departments** of the municipal tier,
  so provinces and departments share their borders. The ids do not change. The
  file grows from 0.1 to 1.5 MB, its licence is the departments' (CC BY 3.0 IGO
  in place of CC BY 2.5), and its features no longer carry `src_shape_id`.
- 39 departments change province, among them the 17 of Entre Ríos, 11 partidos
  of Greater Buenos Aires that were in the City, and 8 comunas of the City that
  were in none; `ARG/ADM2/unassigned.geojson` is gone. They are in the table of
  the next section.
- La Rioja is no longer named "La Roja".

### Fixed — the first level of South Korea, Iraq and Bhutan

- **Their 55 first-level outlines are now drawn from the municipal tier**, as
  Argentina's are. The source had them displaced or too small, most of all the
  cities: Baghdad was 915 km² and is now 5,114, Gwangju was 133 and is now 509.
  Names and ids do not change.
- **The licence of these ADM1 files changes with their source.** South Korea's
  (CC BY 3.0) and Iraq's (CC BY 3.0 IGO) were public domain and **now require
  attribution**; Bhutan's goes from CC BY 3.0 to CC BY 3.0 IGO. Their features
  no longer carry `src_shape_id`.

### Fixed — the first level of 12 more countries

- **279 first-level outlines are now drawn from the tier below**, as Argentina's
  are: Afghanistan, Bangladesh, Belgium, Benin, Brazil, China, Denmark, the
  Dominican Republic, Ecuador, Peru, the Solomon Islands and Vietnam. The
  source had them displaced, by up to several kilometres, or too coarse: none of
  Belgium's three regions had 70 points. Measured against OCHA's
  boundaries, every country's fit improves. The ids do not change, and most of
  the files grow (Brazil's from 1.6 to 2.9 MB).
- **The licence of these ADM1 files changes with their source.** Six were public
  domain and **now require attribution**: Bangladesh, Ecuador, Peru, the Solomon
  Islands and Vietnam (CC BY 3.0 IGO), and the Dominican Republic (CC BY 4.0).
  Brazil's goes from CC BY 2.5 to CC BY 3.0 IGO, and Denmark's from CC BY 4.0 to
  public domain. Their features no longer carry `src_shape_id`.
- Vietnam's Đà Nẵng and Khánh Hòa no longer include islets of the Paracels and
  the Spratlys, whose districts have no province. Peru's Lake Junín is in no
  department, as it is in no province.
- **Misspelt first-level names corrected**, with no change of id: Rio de Janeiro
  (Jeneiro), Rio Grande do Norte (Granda), Rajshahi (Rajshani), Ghazni (Ghanzi),
  Atlantique (Atlanique), Thimphu (Thimpu), Hermanas Mirabal (Hermanas), and
  Hà Nội, which ended in a tab.

### Fixed — units under the wrong parent in 11 more countries

- **52 units change parent**, for the same reason as Brazil's municipalities
  below. Each was checked against two OCHA datasets, the register of units and
  the boundaries, and moved only where both agree.
- The same fields change as in Brazil: the part file, `adm1ISO`, `parentISO`,
  `parentID` and the feature `id`. **If you store any of these ids, update
  them** with this table, which includes Argentina's 39. No id now means another
  place.
- The `unassigned` parts of Fiji, Micronesia and the Solomon Islands are gone.

| Id prefix | Unit | Old id | New id |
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
| `BEL:ADM4:` | Flobecq | `BE-VLG.flobecq` | `BE-WAL.flobecq` |
| `BEL:ADM4:` | Mesen | `BE-WAL.mesen` | `BE-VLG.mesen` |
| `BEL:ADM4:` | Spiere-Helkijn | `BE-WAL.spiere-helkijn` | `BE-VLG.spiere-helkijn` |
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
| `CMR:ADM2:` | Sanaga-Maritime | `unassigned.sanaga-maritime` | `CM-LT.sanaga-maritime-2` |
| `DOM:ADM2:` | Sabana Iglesia | `DO-13.sabana-iglesia` | `DO-25.sabana-iglesia` |
| `FJI:ADM2:` | Rotuma | `unassigned.rotuma` | `FJ-E.rotuma` |
| `IRQ:ADM2:` | Al-Hindiya | `IQ-BB.al-hindiya` | `IQ-KA.al-hindiya` |
| `IRQ:ADM2:` | Al-Kadhmiyah | `IQ-SD.al-kadhmiyah` | `IQ-BG.al-kadhmiyah` |
| `IRQ:ADM2:` | Al-Mada'in | `IQ-DI.al-mada-in` | `IQ-BG.al-mada-in` |
| `IRQ:ADM2:` | Al-Mahmoudiya | `IQ-BB.al-mahmoudiya` | `IQ-BG.al-mahmoudiya` |
| `FSM:ADM2:` | Eauripik | `unassigned.eauripik` | `FM-YAP.eauripik` |
| `SLB:ADM2:` | Malaita Outer Island | `unassigned.malaita-outer-island` | `SB-ML.malaita-outer-island` |
| `SLB:ADM2:` | Temotu Pele | `unassigned.temotu-pele` | `SB-TE.temotu-pele` |
| `SLB:ADM2:` | Ulawa-Ugi | `SB-ML.ulawa-ugi` | `SB-MK.ulawa-ugi` |
| `SLB:ADM2:` | West Honiara | `SB-GU.west-honiara` | `SB-CT.west-honiara` |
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

### Fixed — Nepal's names and Bolivia's provinces

- **Ten of Nepal's 75 districts change name and `id`.** Six carried the name of
  another district or half of one, and four were misspelt. Every id starts with
  `NPL:ADM2:`. The real Bara, Saptari and Jajarkot keep a numbered id, so the
  old ones never point to another district.

| Published name | Name now | Old id | New id |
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

- **Bolivia's ADM2 has its 112 provinces.** The four named Cercado were one
  feature: `BOL:ADM2:BO-B.cercado` is now Beni's only, and
  `BO-C.cercado` (Cochabamba), `BO-O.cercado` (Oruro) and `BO-T.cercado`
  (Tarija) are new. Gualberto Villarroel was in two pieces:
  `BO-L.gualberto-villarroel` is now the whole province and
  `BO-L.gualberto-villarroe` is gone.

### Fixed — districts of China and Vietnam under the wrong province

- **49 of China's 2,391 counties and 23 of Vietnam's 708 districts change
  province**, for the same reason as Brazil's municipalities below: 64 border
  ones were filed under a neighbour (Vu Thu, Thái Bình, was in Nam Định), and
  eight island ones under none. Linzhang, in Hebei, was in Henan and also bore
  the name of its neighbour there, Anyangxian.
- The provinces are those of each country's official codes, read from public
  compilations: the Ministry of Civil Affairs' for China
  ([areacodes](https://github.com/yescallop/areacodes)) and the General
  Statistics Office's, before the 2025 reform, for Vietnam
  ([hanhchinhvn](https://github.com/madnh/hanhchinhvn)).
- The same fields change as in Brazil: the part file, `adm1ISO`, `parentISO`,
  `parentID` and the feature `id`. **If you store any of these ids, update
  them** with the tables below. No id now means another place.
- `CHN/ADM2/unassigned.geojson` is gone. Vietnam's keeps two disputed island
  districts, Hoang Sa and Truong Sa, without a province on purpose. See
  [Disputed boundaries](disputed-boundaries.md).

China; every id starts with `CHN:ADM2:`.

| County | Old id | New id |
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

Vietnam; every id starts with `VNM:ADM2:`.

| District | Old id | New id |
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

### Fixed — Brazilian municipalities under the wrong state

- **61 of Brazil's 5,570 municipalities change state**: 58 border ones were
  filed under a neighbour (Rifaina, São Paulo, was in Minas Gerais), and
  Raposa, Bombinhas and Fernando de Noronha under none. The states are now those
  of IBGE's official register.
- For those 61, the part file, `adm1ISO`, `parentISO`, `parentID` and the
  feature `id` change; names and geometry do not. **If you store any of these
  ids, update them** with the table below, where every id starts with
  `BRA:ADM2:`. No id now means another place.
- `BRA/ADM2/unassigned.geojson` is gone: it has nothing left to hold.
- `parent_fixes.json` records the corrections and `wgj finalize` applies them,
  so a rebuild keeps them.

| Municipality | Old id | New id |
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

### Added

- Every country page of the catalog has its own title, description and intro,
  with the local names of its levels ("Chile GeoJSON: regions, provinces and
  communes"), and a full Spanish version, notes included.
- Every country page of the catalog describes its files with schema.org
  `Dataset` markup, which Google Dataset Search reads.
- A new README: a map drawn from the data, download links for every country
  and level by continent, and the Spanish text in its own `README.es.md`.
- `wgj readme` writes the READMEs' country tables from `data/index.json` (CI
  checks them with `--check`), and `wgj hero` draws their header image.

### Fixed

- The maps on the Spanish catalog pages did not load: the pages asked for
  previews that are published only next to the English ones.
- The catalog's navigation ignored its generated order and labels, so regions
  read "South eastern asia". It uses them now, in both languages.
- The documentation presented the JavaScript packages as published on npm.
  They are not yet, and the pages now say so.

### Changed

- The repository is now `andresgmg/world-geojson`, all lowercase. GitHub and
  `raw.githubusercontent.com` ignore case, so existing links there keep
  working. The documentation site moved to
  `https://andresgmg.github.io/world-geojson/`, and the JSON Schemas' `$id`
  moved with it: update any schema URL you reference.

## [1.4.0] — 2026-12-02

### Added — intermediate levels

- **30 datasets, 2,197 features in 28 territories**: the levels between ADM1
  and the municipal tier, wherever geoBoundaries has them under a permissive
  licence. France's 96 départements (ADM2) and 320 arrondissements (ADM3),
  Italy's 20 regions (ADM2) and 107 provinces (ADM3), and the second level of
  Bangladesh, Bolivia, Bosnia and Herzegovina, Burkina Faso, Cambodia,
  Cameroon, Canada, the Central African Republic, Comoros, Czechia, Germany,
  Greece, Guinea, Madagascar, Mali, Myanmar, Niger, Papua New Guinea, Peru,
  the Philippines, Seychelles and South Africa, plus Algeria's 48 wilayas;
  the arrondissements (ADM3) of Belgium, Martinique and Réunion. The
  repository now holds 499 datasets and 99,381 features.
- One whole-country file per level, never split. Every feature points at its
  ADM1 (`adm1ISO`, `parentISO`, `parentID`); one Cameroonian department
  overlaps no region and is `unassigned`. Municipal features are unchanged
  and keep ADM1 as their parent.
- Left out for their licence (ODbL, CC BY-SA or unclear): France's cantons,
  Spain's provinces, and the intermediate levels of Austria, Switzerland,
  Poland, Hungary, Slovakia, Finland, Belgium (ADM2), Luxembourg, Haiti,
  Ethiopia and Sri Lanka.

### Added — pipeline

- **Intermediate levels.** `countries.json` takes an `intermediate_levels` map
  (level → local term) for the tiers between ADM1 and the municipal tier.
  `wgj fetch` and `wgj build` take them; `wgj build --intermediate` builds only
  them against the committed ADM1, leaving every other file untouched. Each is
  one whole-country file whose features point at their ADM1; the municipal
  tier keeps ADM1 as its parent. `index.json` lists their terms as
  `terms.adm2`/`adm3`/`adm4`.

## [1.3.0] — 2026-12-02

### Added — Oceania

- **26 territories, 46 datasets, 1,391 features**, bringing the repository
  to 243 territories, 469 datasets and 97,184 features: every UN M49 region.
  Six territories have both tiers; Niue and Nauru a first level only; six a
  municipal tier without an ADM1 above it; twelve the outline only.
  Christmas Island, the Cocos (Keeling) Islands and Tokelau ship nothing.
- Fiji, Kiribati, New Zealand and the US Minor Outlying Islands cross the
  antimeridian; upstream already cut them at 180°.
- `name_fixes.json` repairs ten double-encoded New Zealand names
  (`Ōtorohanga`, `Kaipātiki`…).

### Fixed — pipeline

- `wgj build` no longer leaves an empty directory behind for a territory it
  produced nothing for (Tokelau), which `wgj manifest` then turned into an
  invalid manifest.

### Added — Asia

- **51 territories, 106 datasets, 12,399 features**, bringing the repository
  to 217 territories, 423 datasets and 95,793 features. Same sources and the
  same pinned geoBoundaries commit. Twenty territories have both tiers; India
  and Turkmenistan a first level only; Qatar's municipalities are its first
  level; twelve a municipal tier without an ADM1 above it; sixteen the
  outline only.
- **Cyprus** is Natural Earth's Cyprus, Northern Cyprus and the UN buffer
  zone dissolved into one, and **Kazakhstan** includes Baikonur (`NE_MERGE`).
  Taiwan is `TWN`. Kashmir, Palestine, the Golan Heights, Abkhazia, South
  Ossetia and the South China Sea follow Natural Earth's default view; all
  are new cases in [Disputed boundaries](disputed-boundaries.md).
- `SG-ODL-1.0`, the Singapore Open Data Licence, joins the allow-list.
- `name_fixes.json` corrects upstream `shapeName` values, as
  `shapeiso_fixes.json` does codes: China's Guangdong and Ningxia, and
  Macao's unnamed county-level unit.

### Added — pipeline

- `wgj finalize` cuts polygons that cross the antimeridian at 180°
  (`wgj.antimeridian`, pure Python), and `wgj validate` fails on any longitude
  outside −180…180. No published file changes: every one was already cut
  upstream. This prepares Oceania (Fiji, Kiribati, Tuvalu, the Chathams).

### Fixed — release workflow

- Publishing `v1.2.0` failed after the assets were built: `ls -la dist | head`
  under `pipefail` aborts the step once there are more assets than `head`
  reads. The listing is complete now.
- A failed or premature release can be re-published: dispatch the workflow on
  `main` with the tag. The data comes from the tag; the steps and the release
  notes from `main`, so a changelog section written after the tag reaches the
  notes.

## [1.2.0] — 2026-10-22

### Added — Africa

- **60 territories, 125 datasets, 7,934 features**, bringing the repository
  to 166 territories, 317 datasets and 83,394 features. Same sources and the
  same pinned geoBoundaries commit; no licence was added to the allow-list.
- Twenty countries have both tiers; Cameroon, Ethiopia, Kenya, Libya and
  Namibia a first level only; twenty-two a municipal tier without an ADM1
  above it, Réunion and Mayotte among them without an outline (Natural Earth
  draws them inside France); thirteen the outline only.
- **Somalia** is Natural Earth's Somalia and Somaliland dissolved into one
  outline (`NE_MERGE`), matching ISO 3166 and geoBoundaries' districts.
  **Western Sahara** follows Natural Earth's default view. Both, with Abyei,
  Halaib, Ilemi, Chagos, the Scattered Islands and Mayotte, are new cases in
  [Disputed boundaries](disputed-boundaries.md).
- First-level ISO 3166-2 codes corrected in `shapeiso_fixes.json` for Côte
  d'Ivoire (none upstream), South Africa, Zimbabwe, the Central African
  Republic, Benin, Gambia and Sudan. When a fix clears a code, the municipal
  join now falls back to the unit's name instead of leaving its children
  unassigned.

**Not included, and why.** Twenty-nine countries have no first level here and
eleven no municipal tier, because geoBoundaries has them under ODbL or
CC-BY-SA. Namibia's constituencies are left out because seven of them carry
the wrong name. See the [Roadmap](roadmap.md).

**Upstream quirks worth knowing.** Many tiers predate a reform (Burundi,
Angola, Burkina Faso, Mali, the Central African Republic, Ethiopia, Sierra
Leone, Namibia); those countries ship as `review`. Egypt has fourteen units
named "Zemam Out" and two named "Suhag" beside one named "Suhag-2" (pinned in
`id_overrides.json`). Madagascar's 1,579 communes have no first level above
them, so 150 share a name and carry a numeric suffix in their `id`.

### Fixed — JavaScript build

- The CommonJS builds use `"moduleResolution": "Node10"` again: TypeScript
  5.9, which the workspaces are pinned to, rejects `Bundler` with
  `"module": "CommonJS"`, and `npm run build` failed on `main`.

### Fixed — pipeline

- A country whose first `wgj build` fails no longer leaves a half-built
  directory behind, which `--skip-existing` used to take for finished.

### Changed

- The `geoworld` clients (Python and JavaScript) default to data `1.1.0`.
  This ships with the next `python-v*` and `js-v*` tags; until then, pass
  `version="1.1.0"` / `{ version: "1.1.0" }` to read Europe.

## [1.1.0] — 2026-10-21

### Added — Europe

- **51 territories, 97 datasets, 59,265 features**, bringing the repository to
  106 territories, 192 datasets and 75,460 features. Same sources as the
  Americas: Natural Earth outlines, geoBoundaries `gbOpen` first-level and
  municipal tiers under permissive licences only.
- Seventeen countries have both tiers (Belgium, Bulgaria, Bosnia and
  Herzegovina, Belarus, Germany, Denmark, Spain, France, the United Kingdom,
  Greece, Ireland, Italy, North Macedonia, the Netherlands, Norway, Romania,
  Sweden); eight a first level only; Iceland, Luxembourg, Portugal and Ukraine
  a municipal tier without an ADM1 above it; twenty-two the outline only.
- **Kosovo** is published as `XKX`, a user-assigned code, from Natural Earth's
  `KOS` unit, with the dispute stated in its manifest. Crimea, Gibraltar and
  Kosovo are new cases in [Disputed boundaries](disputed-boundaries.md).
- **Three attribution-only licences** on the allow-list: `OGL-UK-3.0`
  (United Kingdom), `DL-DE-BY-2.0` (Germany) and `ODC-By-1.0` (France's
  communes). ODbL stays out; the copyleft check no longer mistakes Open Data
  Commons Attribution for it.
- **ADM5** joins the data contract (schemas, both `geoworld` clients, the
  pipeline) for France's 35,010 communes, published as 13 region parts plus
  `unassigned` — the 129 overseas communes — with no combined file.
- Spain's and Belgium's first level get their ISO 3166-2 codes from
  `shapeiso_fixes.json`: upstream, every Spanish unit carries `ESP` and the
  Belgian ones three-letter region codes.

**Not included, and why.** Nineteen countries have no first level here and
seventeen no municipal tier, because geoBoundaries has them under ODbL,
CC-BY-SA or swisstopo's own licence. Svalbard and Jan Mayen ships nothing:
Natural Earth draws both inside Norway. Intermediate levels (France's
départements, Italy's regions and provinces, Germany's government regions)
are not built yet. See the [Roadmap](roadmap.md).

**Upstream quirks worth knowing.** Germany's coastal and lakeside districts
come as a land and a water polygon under the same name; they are merged
(`dissolve_by_name` in `countries.json`), giving 401 districts. Hungary's
metadata counts 20 first-level units and the file has 19: Budapest is drawn
inside Pest county. Italy's ADM1 is the five NUTS 1 macro-regions. Several
municipal tiers predate a reform (Belgium 2018, Norway 2013, Ukraine 2006) —
those countries ship as `review`.

### Changed — pipeline

- geoBoundaries is read from a pinned commit of its repository
  (`wmgeolab/geoBoundaries@5c25134`) instead of its API: the catalogue from
  `releaseData/geoBoundariesOpen-meta.csv`, the files through Git LFS media
  URLs. A rebuild fetches the same bytes; moving to a newer release is a
  one-line change to `GB_REF`.
- A level too dense for a 2 MB preview even at the coarsest simplification
  now ships without one (Spain ADM3, France ADM5, Italy ADM4) and
  `wgj validate` warns, instead of the build stopping.
- A first-level `shapeISO` equal to the country code is no longer used as the
  split key.

### Added — framework adapters

- **`geoworld-maplibre`** (`packages/js/geoworld-maplibre`, npm):
  `addBoundaries(map, client, iso3, level, { part?, preview?, fill?, line?,
  before?, fit? })` adds a level as a GeoJSON source plus fill and line
  layers and returns a handle with `remove()`; `sourceSpec`, `collection`,
  `fitToBounds`, `whenStyleReady`, `setFeatureState` and `clearFeatureState`.
  The source data carries `properties.id` with `promoteId: "id"`, so
  MapLibre feature state works with the stable World GeoJSON ids.
- **`geoworld-leaflet`** (`packages/js/geoworld-leaflet`, npm):
  `withLeaflet(L)` → `bounds`, `boundaries` and `addBoundaries` (an
  `L.GeoJSON` with `fit` from the index bbox); `layerById`, `toLatLngBounds`,
  `collection`. Leaflet is handed in, never imported.
- **`geoworld-react`** (`packages/js/geoworld-react`, npm): `GeoWorldProvider`
  and `useIndex`, `useCountries`, `useCountry`, `useBoundaries`, `useFeature`,
  `useChildren`, `useResource`, over a small keyed store (`createStore`,
  `keys`) that dedupes loads and renders cached data on the first pass.
- All three have zero runtime dependencies (`geoworld` and the framework are
  peers), ship ESM, CommonJS and types, and are tested with `node:test`
  against fakes. `examples/` has a page per adapter (`just examples`).
- The JavaScript packages now share one version (`0.2.0`); the `js-vX.Y.Z`
  tag publishes all four, skipping any already on the registry.
- Documentation: [MapLibre](../libraries/maplibre.md),
  [Leaflet](../libraries/leaflet.md), [React](../libraries/react.md).

### Added — onboarding

- Issue forms under `.github/ISSUE_TEMPLATE/`: **New country or territory**
  (source, SPDX licence from the allow-list, where the licence is stated,
  levels, vintage), **Data problem** (dataset path, feature `id`, data
  version, kind of problem, evidence) and **Library bug** (package, version,
  runtime, reproduction). Blank issues are off.
- A pull request template with the checks CI runs, and `CODEOWNERS` so
  review requests reach the maintainer.

### Removed

- The `scripts/*.py` compatibility shims kept since the pipeline became a
  package (`build_data.py`, `build_index.py`, `build_manifest.py`,
  `fetch_sources.py`, `finalize_geojson.py`, `gen_catalog.py`,
  `validate_data.py`). `wgj <command>` is the only entry point; the MkDocs
  hook is `pipeline/mkdocs_hook.py`.

### Changed

- `geoworld` (npm) is 0.2.0 with no API change, to move in lockstep with
  the adapters. The root `package.json` now requires Node ≥ 20, as the
  packages already did.

### Added — client libraries

- **`geoworld` for Python** (`packages/python/geoworld`, PyPI): a thin client
  with zero dependencies. `GeoWorld("1.0.0")` reads `data/index.json` at a
  pinned data release, downloads files on demand, caches them under the
  platform cache directory and verifies every `sha256` against the index;
  `get`, `get_part`, `iter_parts`, `preview`, `find`, `parent`, `children`,
  `search`, `url`, `bbox` and, with the `geopandas` extra, `to_geopandas`.
- **`geoworld` for JavaScript/TypeScript** (`packages/js/geoworld`, npm): the
  same API, `async`, ESM and CommonJS, zero dependencies, on `fetch` and Web
  Crypto (Node ≥ 20, browsers). `geoworld/node` adds an on-disk cache with the
  same layout as the Python client's.
- `fixtures/expected/fixtures.json`: a golden both clients must reproduce
  byte for byte, checked in CI, so the two cannot drift apart.
- Workflows `publish-python.yml` (tag `python-vX.Y.Z`, PyPI trusted
  publishing) and `publish-js.yml` (tag `js-vX.Y.Z`, npm with provenance),
  and a `js-client` job in `ci.yml` (Node 20 and 22).
- Documentation: [Client libraries](../libraries/index.md),
  [Python](../libraries/python.md), [JavaScript](../libraries/javascript.md).

### Added — pipeline package

- **The `wgj` command.** The pipeline is now an installable Python package,
  `wgj` under `pipeline/` — `pip install -r requirements-dev.txt`, or
  `pip install -e ./pipeline[pipeline]` on its own — with one subcommand per
  step: `wgj fetch`, `wgj build`, `wgj finalize`, `wgj previews`,
  `wgj manifest`, `wgj index` and `wgj validate`, each with `--help`;
  `python -m wgj` is the same thing. Documented in
  [Data pipeline](../contributing/pipeline.md).
- `wgj all CHL`: build → previews → manifest → index → validate for the
  countries named, stopping at the first failure.
- `fixtures/data/`: three small territories — Aruba, Barbados and a reduced
  Dominican Republic — with their `index.json`. The test suite runs on them
  (`pytest` from the repository root, no data checkout needed;
  `WGJ_DATA=<dir>` points the package at another tree), and the client
  libraries will use them later.

### Changed

- `scripts/*.py` are now ten-line compatibility shims that call into the
  package. They stay for one release and retire in Phase 4 of the
  [Roadmap](roadmap.md); write `wgj` from now on.
- `scripts/make_previews.mjs` is removed: `wgj previews` (Python) generates
  the previews, still running mapshaper through Node, and `npm run previews`
  now calls it.
- The registries moved into the package: `pipeline/src/wgj/tables/` holds
  `countries.json`, `shapeiso_fixes.json`, `id_overrides.json` and
  `iso3166_2.json`, formerly under `scripts/`.
- The MkDocs catalog hook is `pipeline/mkdocs_hook.py`, which re-exports
  `wgj.catalog`; building the docs needs nothing beyond
  `requirements-docs.txt`.
- **Every preview was regenerated once by the Python port.** The bytes
  changed; geometry, properties and ids are identical, so a map drawn from a
  preview still joins to the full data. The manifests' `preview_bytes` and
  `data/index.json` follow. A patch-level data change: nothing changed in
  any full-resolution file.
- CI: the data workflow runs `wgj validate --checksums`,
  `wgj finalize --check data/earth/*/`, `wgj index --check` and a
  `wgj manifest data/earth/*/` regeneration that must leave no diff; the
  code workflow runs ruff, mypy and pytest on the fixtures, then regenerates
  the ABW, BRB and DOM previews with `wgj previews` and fails on any
  difference.

### Removed

- The documentation site no longer shows "last updated" stamps or renders
  social (Open Graph) preview cards. Together they cost GitPython, Cairo,
  Pillow, an `apt` step and a full-history clone on every docs build; the
  docs toolchain drops from 46 to about 30 packages and CI uses a shallow
  clone.

## [1.0.0] — 2026-09-24

The first tagged release, cut from `main` once the data contract merges.
Everything in this section ships in it: the contract, the engineering hygiene,
the Americas, the pipeline and the documentation site.

### Added — data contract v1

- **A stable Feature `id` on every one of the 16,195 features**,
  `{ISO3}:{LEVEL}:{key}`, unique across the repository: the real `shapeISO`
  when there is one (`CHL:ADM3:01402`, `USA:ADM1:US-SD`), otherwise a
  name-based key (`USA:ADM2:US-SD.davison`, `COL:ADM2:san-rafael`), with a
  deterministic numeric suffix on name collisions. Manual keys can be pinned
  in `scripts/id_overrides.json` (empty today).
- **Hierarchy fields everywhere they apply**: `adm1ISO` on every feature
  below ADM1 when the country has one, combined files included (13,181
  features); `parentISO` and `parentID` — the parent's `id` — on every
  feature with a published parent level (16,063 features), in every country
  rather than only Chile.
- **`data/index.json`**, the global index: every territory and dataset in one
  340 KB file (39 KB gzipped), manifests embedded verbatim, no timestamp, so
  it is byte-deterministic. Generated by `scripts/build_index.py`.
- **JSON Schemas** in `schemas/` (draft 2020-12) for the manifest, the index,
  a feature, its properties and the country registry, published at
  `https://andresgmg.github.io/world-geojson/schemas/`. The licence allow-list
  is now the manifest schema's `license` enum, and `fetch_sources.py` maps
  upstream licence text onto the same ids.
- **`scripts/finalize_geojson.py`**, the pipeline step that writes the ids,
  the hierarchy, the `shapeISO` corrections, the bbox and the canonical file
  layout (one feature per line, compact, 6 decimals; a no-op when re-run).
  `build_data.py` runs it itself; `--check` verifies committed data in CI.
- **Release workflow**: pushing a tag `vX.Y.Z` publishes a GitHub Release
  with `world-geojson-vX.Y.Z-{ISO3}.zip` per territory,
  `world-geojson-vX.Y.Z-all.zip`, `index.json` and `SHA256SUMS`, with the
  matching section of this changelog as its notes.
- `CITATION.cff` at the repository root.
- `build_data.py --resplit`, which re-derives parents and split parts from the
  committed files after a `shapeISO` correction, without a rebuild from
  source.
- Validation upgrades in `validate_data.py`: JSON Schema validation of every
  manifest, the index, the registry and every feature of every
  full-resolution file; feature ids unique per file; every `parentID`
  resolves; in-file `bbox` equals the coordinates; manifest feature counts
  equal the files; `--checksums` re-hashes every file. CI also runs
  `finalize_geojson.py --check` and `build_index.py --check`.

### Changed — breaking against the unreleased 0.x `main`

No tag existed, so nothing was pinned; code written against `main` should
still know:

- `shapeISO` no longer carries geoBoundaries' opaque id where the upstream
  has no code. It is `""` on 15,364 features across 22 municipal datasets
  (14,797 ADM2, 501 ADM3, all 66 ADM4); `src_shape_id` keeps the upstream id.
- Three upstream codes corrected from `scripts/shapeiso_fixes.json` —
  South Dakota `SU-SD` → `US-SD`, Ciudad de México `MX-MEX` → `MX-CMX`,
  Cotopaxi `EC-H` → `EC-X` — and Belize's ADM2 codes cleared, since they
  repeated the district's. `shapeISO` is now unique within every level where
  it is non-empty.
- The split parts follow the corrected codes: `USA/ADM2/SU-SD.geojson` is now
  `US-SD.geojson` (66 counties); `MEX/ADM2/MX-CMX.geojson` (16 alcaldías) and
  `ECU/ADM2/EC-X.geojson` (7 cantons) are new, and `MX-MEX.geojson` (now 125
  municipios) and `EC-H.geojson` (now 10 cantons) shrank accordingly.
- Every full-resolution file and preview was rewritten in the canonical
  layout, so the `bytes` and `sha256` of every file, and every manifest,
  changed. Geometry is unchanged.

### Fixed — data contract v1

- The in-file `bbox` of 13 files was the pre-simplification extent; it now
  equals the coordinates in every file, and CI checks it.
- Previews now carry the feature `id`, so a map drawn from a preview joins to
  the full data.

### Added — engineering hygiene

- `pyproject.toml` with `ruff`, `mypy` and `pytest` configuration, and a
  `tests/` suite for the pipeline scripts.
- `justfile`, `.pre-commit-config.yaml` and `.editorconfig`.
- CI workflow `ci.yml` running lint and tests on every pull request;
  `validate-data` now also runs on pushes to `main`.

### Fixed — pipeline and site

- The docs site lost its preview maps: the docs workflow's sparse checkout
  excluded the `preview/` files the maps are served from.
- `fetch_sources.py` downloaded the 297 MB Chile archive for every scope, not
  only when Chile was requested, and extracted it even under `--dry-run`.
- `build_data.py` exited 0 after failures.
- `validate_data.py --help` ran the whole validation instead of printing help,
  and checked the required properties on the first feature of each file only;
  it now checks every feature.
- `gen_catalog.py` missed a changed preview when the new file had the same size
  as the old one.
- `make_previews.mjs` processed its inputs in filesystem order, so output was
  not reproducible across platforms.

### Docs

- Every page under Reference and About brought in line with the data as
  shipped: the property set actually present (`src_shape_id`, where `adm1ISO`
  and `parentISO` exist; `shapeID` and `shapeNameEn` never did), the real
  manifest fields, the split rules and unsplit territories, Chile's four
  levels, the known `shapeISO` issues, and the platform roadmap.

### Added — the Americas

- **55 territories, 95 datasets, 16,195 features.** Country outlines from
  Natural Earth 10m (public domain); first-level and municipal divisions from
  geoBoundaries `gbOpen`, permissive licences only; Chile from IDE Chile.
- Municipal levels are split by first-level parent. The parent is derived by
  largest-overlap spatial join, because geoBoundaries carries no parent
  reference and frequently ships an empty `shapeISO`.
- Each dataset records its own licence, upstream provider and vintage. A
  country-level licence would be a false claim: Brazil's outline is public
  domain, its states CC BY 2.5 and its municipalities CC BY 3.0 IGO.
- mapshaper is pinned in `package.json` and installed locally rather than
  resolved through `npx` on every call.

**Not included, and why.** Fifteen countries have no first-level divisions
because their geoBoundaries ADM1 is ODbL or CC-BY-SA. Bonaire/Sint Eustatius
and Saba and Bouvet Island ship nothing at all. Jamaica's and Saint Lucia's
ADM2 were left out as apparently mis-tiered — 827 units against 14 parishes,
547 against 10 quarters. See the [Roadmap](roadmap.md).

**Upstream quirks worth knowing.** geoBoundaries' `admUnitCount` metadata
disagrees with the files it serves in several cases (Suriname reports 62 ADM2
units and ships 58); the counts here are what the files actually contain.
Argentina's ADM1 omits the Autonomous City of Buenos Aires, so its 8 comunas
overlap no province and are kept in an `unassigned` part rather than dropped.
Ecuador and Peru each ship an ADM1 whose `shapeISO` contains an asterisk.

### Added — data pipeline and Chile

- **Chile at `data/earth/CHL/`**, from IDE Chile's *División Política
  Administrativa* 2023 under CC BY: 16 regions, 56 provinces and 345 communes.
  The provincial tier had no openly licensed source before now.
- The municipal level is **split by region** into 16 files so no single file is
  unwieldy, plus a whole-country file where it fits under the CDN ceiling.
- Ingestion pipeline: `fetch_sources.py`, `build_data.py`,
  `build_manifest.py`, `make_previews.mjs`, and a curated
  `scripts/countries.json` recording which ADM level is each country's
  municipal tier.
- All geometry simplified to a **100 m ground tolerance**, recorded per dataset
  in the manifest. A distance rather than a percentage, so the whole repository
  shares one real-world resolution.
- `validate-data.yml` — checks manifests against a clean regeneration, verifies
  split parts sum to the level total, enforces size budgets, and rejects any
  `source.license` outside the permissive allow-list.
- Interactive preview maps, served from the docs site itself so they work under
  `mkdocs serve` and during PR review rather than depending on CDN propagation.

### Changed

- **Chile's source moved from BCN to IDE Chile DPA 2023.** geoBoundaries was
  evaluated and rejected for Chile: its ADM2 is OpenStreetMap under ODbL, and
  its communes are a 2020 vintage.
- **geoBoundaries is no longer described as a CC BY 4.0 source.** `gbOpen` is a
  container of per-file licences and 33% of its Americas entries are copyleft.
  `contributing/sources.md` was wrong and has been corrected.
- Natural Earth is now the designated source for country outlines.

### Deprecated

- `regiones.geojson`, `comunas.geojson` and their `.json` duplicates remain at
  the repository root, unchanged, for one full major version. They are not
  byte-equivalent to their replacements — different source, schema and
  resolution.

### Added — documentation site

- Documentation site built with MkDocs and Material for MkDocs, deployed to
  GitHub Pages.
- Written conventions for repository layout, administrative levels, property
  schema, coordinate reference systems and planetary bodies.
- Approved-source list and licensing policy, including the explicit exclusion
  of GADM and the share-alike problem with OpenStreetMap.
- Disputed-boundaries policy.
- Code of conduct.
- Catalog generator (`scripts/gen_catalog.py`) producing dataset pages from
  `manifest.json` sidecars.
- CI workflow building the site with `--strict` on pull requests and deploying
  to GitHub Pages on `main`.

### Fixed

- `.gitattributes` now pins `*.geojson` to LF line endings. Previously
  `* text=auto` caused CRLF conversion on Windows checkout, making the working
  file 1.8 MB larger than the stored blob and producing checksums that could
  not match Linux CI or `raw.githubusercontent.com`.

### Planned — breaking

The legacy root files are removed in the next major release. See
[Versioning & stability](versioning.md#the-legacy-root-files).

---

## [0.2.0] — 2023

### Added

- `comunas.geojson` — 343 Chilean communes.
- `comunas.json` — byte-identical duplicate.

## [0.1.0] — 2023

### Added

- `regiones.geojson` — 16 Chilean regions.
- `regiones.json` — byte-identical duplicate.
- MIT licence.

Source for both: Biblioteca del Congreso Nacional de Chile (BCN) / IDE Chile.

--8<-- "abbreviations.md"
