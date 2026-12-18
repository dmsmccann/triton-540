# Archived component datasheets

This directory holds project-local copies of documentation for obsolete and
historical components used in the Ten-Tec Triton IV Model 540 reconstruction.
KiCad symbols should point to these local files so the design does not depend
on external links remaining available.

## 80307 low-pass filters

- File: [TenTec_80307_LPFilter_1978.pdf](TenTec_80307_LPFilter_1978.pdf)
- Manufacturer: Ten-Tec
- Document: *80307 LP Filter*, drawing dated January 1978
- Original publication: *Model 540 Owner’s Manual*, service section
- Extracted page: Local manual PDF page 46 / printed page 3-30, including the circuit description, schematic, and assembly photograph
- Assembly: 80307, C1–C16, L1–L10, and S1A/S1B
- Archive source: [Ten-Tec’s Model 540 documentation listing](https://www.tentec.com/obsolete-product-documentation-list/). This excerpt was extracted from the project’s [local manual scan](../literature/540%20Triton%20Owner%20Manual.pdf).
- SHA-256: `d815707f3920c61039f59d66833db109224472a660b4ba5b0c2f76fed362ec12`

This is the factory assembly reference. Ten-Tec specifies 1,000 V mica
capacitors and the coil inductances, and gives the switch wiring. Individual
capacitor, coil-core, and switch manufacturer part numbers are undocumented.

## 80308 crystal calibrator

These Texas Instruments device sheets support IC-1 and IC-2 on manual PDF
page 37 / printed page 3-21.  Their pin tables are the authority for the custom
symbol pin numbers; the symbol graphics deliberately follow Ten-Tec's compact
1977 drawing instead of TI's modern logic-symbol style.

### SN7400 (IC-1)

- File: [TexasInstruments_SN7400_SDLS025D_2017.pdf](TexasInstruments_SN7400_SDLS025D_2017.pdf)
- Manufacturer: Texas Instruments
- Document: *SNx400, SNx4LS00, and SNx4S00 Quadruple 2-Input Positive-NAND Gates*, SDLS025D
- Original publication: December 1983; revised May 2017
- Extracted pages: Source PDF pages 1 through 8, including the SN7400 function, 14-pin top-view pinout, pin table, ratings, operating conditions, and electrical characteristics
- Used by: assembly 80308, IC-1
- Archive source: <https://www.ti.com/lit/ds/symlink/sn7400.pdf>
- Archived file SHA-256: `F14B6E12EE4EC2E4747F368A64996F36B7938D9229F27CC9AFFA7FC1C222F54B`

### SN7476 (IC-2)

- File: [TexasInstruments_SN7476_SDLS121_1988.pdf](TexasInstruments_SN7476_SDLS121_1988.pdf)
- Manufacturer: Texas Instruments
- Document: *Dual J-K Flip-Flops With Preset and Clear*, SDLS121
- Original publication: December 1983; revised March 1988
- Extracted pages: Source PDF pages 1 through 6, the complete device sheet including the SN7476 N-package top-view pinout, function table, ratings, operating conditions, and electrical characteristics
- Used by: assembly 80308, IC-2
- Archive source: <https://www.ti.com/lit/ds/symlink/sn5476.pdf>
- Archived file SHA-256: `9B735D82BEC19D9AAFD87420BDBD82FC6C475281F6D70C7F770E0AF13895093B`

## RCA 40823

- Used by: `80166` receiver RF amplifier (Q1) and `80279` product detector (Q79-3)
- File: `RCA_40823_SC-15_1971.pdf`
- Manufacturer: RCA Corporation, Solid-State Division
- Document: *RCA Transistor, Thyristor & Diode Manual*, Technical Series SC-15
- Original publication: 1971
- Extracted pages: printed pages 386 through 388 (40821, 40822, and 40823
  electrical data) and printed page 670 (JEDEC TO-72, RCA outline No. 28)
- Note: RCA specifies the 40823 as identical to the 40821 except for the listed
  ratings and characteristics, and refers to the 40822 for typical curves.
- Archive source:
  <https://www.worldradiohistory.com/BOOKSHELF-ARH/Technology/RCA-Books/RCA-Transistor-Thyristor-%26-Diode-Manual-1971.pdf>
- Archived file SHA-256:
  `AC18E00AAA3F6D3BE2EAAB2780D9C1DC1EC17F6025724F54BAAE7D126BE33B09`

## MC1747 / MC1747C

- Used by: `80279` AGC and audio preamplifier and the `80282` IC-2
  two-stage microphone amplifier.
- Simulation reference for Model `245`: Motorola identifies the MC1747CL
  as a pin-for-pin and electrical equivalent of the µA747C on printed
  page 3-83. The schematic links to the Fairchild datasheet below.
- File: `MC1747_MC1747C_Motorola_1976.pdf`
- Manufacturer: Motorola Semiconductor Products Inc.
- Document: MC1747 / MC1747C dual operational amplifier, document DS 9254
- Original publication: 1976 Motorola Semiconductor Data Library, Volume 6,
  Series B, *Linear Integrated Circuits*
- Extracted pages: printed pages 3-83 through 3-86 (four-page device sheet)
- Archive source:
  <https://www.bitsavers.org/components/motorola/_dataBooks/1976_Motorola_Semiconductor_Data_Library_Volume_6_Series_B_Linear_Integrated_Circuits.pdf>
- Archived file SHA-256:
  `D2F00DBC59EEE32FA07F4A339DD53DEB0EA124C4779C71F2E761D8EE11318594`

## Fairchild µA747C

- File: [Fairchild_uA747C_LinearIntegratedCircuitsDataCatalog_1973.pdf](Fairchild_uA747C_LinearIntegratedCircuitsDataCatalog_1973.pdf)
- Manufacturer: Fairchild Semiconductor
- Document: µA747 Dual Frequency Compensated Operational Amplifier
- Original publication: Fairchild `The Linear Integrated Circuits Data Catalog`
  (1973)
- Extracted pages: source PDF pages 73–79 (printed 3-65 through 3-71), the
  complete µA747/µA747C device sheet, and source PDF page 514 (printed 9-5),
  which includes outline 7A for the 14-lead DIP. The 747C DIP order code
  is 747DC.
- Used by: Model `245` CW filter, IC45-1 and IC45-2.
- Archive source:
  <https://bitsavers.trailing-edge.com/components/fairchild/_dataBooks/1973_Fairchild_Linear_Integrated_Circuits_Data_Catalog.pdf>
- Archived file SHA-256:
  `6B37566CD87FA3E575479BA91235ACEACCE9F1EA430729472F4840AA93E3E8C0`

## 80279 IF-AGC

### MPS3693 (Q79-1, Q79-2)

- File: [Motorola_MPS3693_DiscreteSemiconductorData_1974.pdf](Motorola_MPS3693_DiscreteSemiconductorData_1974.pdf)
- Manufacturer: Motorola
- Document: *MPS3693 / MPS3694 NPN Silicon Annular Transistors*
- Original publication: *Discrete Products, Series A, Volume 3, Data Sheets for Motorola Non-Registered Type Numbers* (1974)
- Extracted pages: Source PDF pp. 911–912, printed pp. 894–895. Includes TO-92 case 29-02, style 1 (1 = emitter, 2 = base, 3 = collector).
- Used by: assembly 80279, Q79-1 and Q79-2
- Archive source: <https://bitsavers.trailing-edge.com/components/motorola/_dataBooks/1974_Motorola_Discrete_Semiconductor_Series_A_Vol3_Non-Registered_Type_Numbers.pdf>
- Archived file SHA-256: 70D8F9F96AD090D12AA733E10D7D4B804EC2A7404227CB28DF05D9A9B527372A

### HP 5082-3379 (D79-1 through D79-3)

- File: [HP_5082-3379_DiodeAndTransistorDesignersCatalog_1984.pdf](HP_5082-3379_DiodeAndTransistorDesignersCatalog_1984.pdf)
- Manufacturer: Hewlett-Packard
- Document: *PIN Diodes for RF Switching and Attenuating*
- Original publication: *Microwave Semiconductor Diode and Transistor Designers Catalog*, 1984–85 edition
- Extracted pages: Source PDF pp. 244–247, printed pp. 229–232. Includes HP Outline 15 glass axial package, the 5082-3379 electrical specifications, and typical curves.
- Used by: assembly 80279, D79-1 through D79-3
- Archive source: <https://bitsavers.trailing-edge.com/components/hp/1984_Transistor_and_Diode_Designers_Handbook.pdf>
- Archived file SHA-256: 412FD082C5925D2D25D45A68DE90B5D4BF5F9E629F6F0043598B22AAABBEE222

## 80274 audio power amplifier

These archives support the parts shown on manual PDF page 35 / printed page 3-19.
The manufacturer documents are primary evidence; the hosting sites are archives.
Later datasheet revisions are identified below and are not proof of the production
lot or package revision fitted to this radio. No substitute parts are assigned.

### MPSU01 (Q74-1, Q80-4, Q80-7)

- File: [Motorola_MPSU01_TechnicalData_undated.pdf](Motorola_MPSU01_TechnicalData_undated.pdf)
- Manufacturer: Motorola Semiconductor Products
- Document: *MPS-U01 / MPS-U01A NPN Silicon Audio Transistors, Semiconductor Technical Data*
- Original publication: Undated original; scan creation date is not the publication year
- Extracted pages: Both device pages; case 152-02 and E-B-C lead numbering appear on page 1
- Used by: assembly 80274, Q74-1; assembly 80280, Q80-4 and Q80-7
- Archive source: <https://datasheet4u.com/pdf/505844/MPSU01.pdf>
- Archived file SHA-256: 36074E59597EBAD8F55A46C62B235A8F31B9F6712FD52B6E3EC39E4E847FE000

### MPS6514

- File: [Motorola_MPS6514_DeviceData_undated.pdf](Motorola_MPS6514_DeviceData_undated.pdf)
- Manufacturer: Motorola Semiconductor Products
- Document: *MPS6512 through MPS6519 Amplifier Transistor*
- Original publication: Undated device page; package supplement from 1991 DL126 Rev. 3
- Extracted pages: Device printed page 2-204; appended package/style page 8-2 (PDF page 837) from 1991 DL126 Rev. 3. Style 1 is 1=E, 2=B, 3=C; the later case 29-04 outline is supplementary, while the device page specifies case 29-02
- Used by: assembly 80274, Q74-3; assembly 80279, Q79-4 through Q79-6;
  assembly 80282, Q1 through Q3;
  Model 249 noise blanker, Q49-1 through Q49-5; assembly 80280,
  Q80-1, Q80-2, Q80-5, Q80-8, and Q80-9; assembly 80285, Q85-1 and Q85-2;
  assembly 80281, Q81-2 through Q81-4; assembly 80284, Q84-1 through Q84-3;
  assembly 80289, Q89-2 and Q89-4 (MPS6514), and Q89-5 (MPS6512);
  assembly 80308, Q08-1 (MPS6514)
- Archive source: <https://datasheet4u.com/pdf/1115234/MPS6514.pdf>
- Package supplement source: <https://www.bitsavers.org/components/motorola/_dataBooks/1991_DL126r3_Motorola_Small-Signal_Transistors_FETs_and_Diodes.pdf>
- Archived file SHA-256: E9A2791869ED3FDE04CC2622717A615A8F2C78B47AEB910D0CD93B5A73E7CB82

### 2N4870 (Q74-2)

- File: [Motorola_2N4870_ThyristorDeviceData_undated.pdf](Motorola_2N4870_ThyristorDeviceData_undated.pdf)
- Manufacturer: Motorola Semiconductor Products
- Document: *2N4870 / 2N4871 PN Unijunction Transistors, Thyristor Device Data*
- Original publication: Undated device pages; package supplement from 1991 DL126 Rev. 3
- Extracted pages: Device printed pages 3-22 through 3-26; appended package/style page 8-2 (PDF page 837) from 1991 DL126 Rev. 3. Case 29 style 9 is 1=B1, 2=E, 3=B2
- Used by: assembly 80274, Q74-2
- Archive source: <https://datasheet.octopart.com/2N4870-Motorola-datasheet-180793037.pdf>
- Package supplement source: <https://www.bitsavers.org/components/motorola/_dataBooks/1991_DL126r3_Motorola_Small-Signal_Transistors_FETs_and_Diodes.pdf>
- Archived file SHA-256: 3FBFE4898E3A0DED2CEFB50942763706FAECF680F558580B240C8897FA77EA2A

### LM380N (U74-1)

- File: [National_LM380_DS006977_2000.pdf](National_LM380_DS006977_2000.pdf)
- Manufacturer: National Semiconductor
- Document: *LM380 2.5W Audio Power Amplifier, DS006977*
- Original publication: August 2000
- Extracted pages: Source PDF pages 2 through 8 (manufacturer device pages 1 through 7, including the N14A DIP-14 package); distributor cover and final notes page omitted
- Used by: assembly 80274, U74-1
- Archive source: <https://datasheet.octopart.com/LM380N-National-Semiconductor-datasheet-7275687.pdf>
- Archived file SHA-256: 2A93CBCC4B527A974060AC2FE1396408B5B9E5A819E0162A482459EF5F6C0398

### 1N4154

- File: [Fairchild_1N4154_DiscretePowerAndSignal_1998.pdf](Fairchild_1N4154_DiscretePowerAndSignal_1998.pdf)
- Manufacturer: Fairchild Semiconductor
- Document: *1N4154 High Conductance Fast Diode, Discrete Power and Signal Technologies*
- Original publication: Revision A, September 21, 1998 (copyright 1997)
- Extracted pages: Source PDF page 1, including DO-35 dimensions and cathode band; trademark page omitted
- Used by: assembly 80274, D74-1; assembly 80279, D79-4 through D79-7;
  assembly 80280, D80-1 and D80-2;
  assembly 80281, D81-1 through D81-3; assembly 80284, D84-1 through D84-5;
  assembly 80289, D89-1
- Archive source: <https://www.sm0vpo.com/_pdf/1N/1N4154.pdf>
- Archived file SHA-256: 0F6607CE3231C1A442E40ED800AEFC8D2FCE1A501A83BF57C706B4C019EE583B

### D74-2: documented value, unidentified device

The manual specifies only an **8.2 V Zener**. Manufacturer, part number,
power rating, and package are unknown. Its placed-symbol Datasheet field
therefore remains blank; linking a named replacement would misrepresent the
source. Its Evidence field records this limitation.

For simulation only, D74-2 uses a Diodes Incorporated 1N4738A model as an
explicitly identified 8.2 V stand-in. The following archived data sheet is
linked through the placed symbol's `Simulation_Model_Datasheet` field, not
its physical `Datasheet` field:

- File: [DiodesInc_1N4728A-1N4761A_DS18007_2015.pdf](DiodesInc_1N4728A-1N4761A_DS18007_2015.pdf)
- Manufacturer: Diodes Incorporated
- Document: *1N4728A - 1N4761A, 1.0W Zener Diode*, DS18007 Rev. 20-4
- Original publication: December 2015 document metadata; obsolete-device archive
- Extracted pages: Complete three-page device document; page 1 ratings and
  DO-41 package, page 2 electrical table including 1N4738A, page 3 curves
- Used by: assembly 80274 D74-2 simulation stand-in only; not evidence of the
  original installed part
- Archive source: <https://www.diodes.com/datasheet/download/1N4728A%20%28Discontinued%29.pdf>
- Archived file SHA-256: 85D9C5328B485E4BE02FFC474D69031423C9A2D6E548BFFC2F187CF97323627E

### LM380N / ULN2280B choice

The manual explicitly lists LM380N / ULN2280B. The schematic represents the
documented LM380N alternative with all 14 physical pins. Pins 9 and 13 are
internal NCs; pins 3, 4, 5, 7, 10, 11 and 12 are grounded. The local symbol
changes the drawing arrangement, not the pinout. The ULN2280B is noted as a
manual alternative, not silently substituted or modeled.

## 80282 SSB generator

### CA3053 (IC-1)

- File: [Harris_CA3053_File382.3_1996.pdf](Harris_CA3053_File382.3_1996.pdf)
- Manufacturer: Harris Semiconductor
- Document: *CA3028A, CA3028B, CA3053 Differential/Cascode Amplifiers for Commercial and Industrial Equipment from DC to 120 MHz*, File Number 382.3
- Original publication: November 1996
- Extracted pages: Complete 12-page manufacturer device document, including the CA3053 metal-can top-view pinout, common internal schematic, ratings, operating conditions, electrical characteristics, and package outline
- Used by: assembly 80282, IC-1 balanced modulator; the Ten-Tec drawing identifies the device as CA3053 on manual PDF page 40 / printed page 3-24
- Archive source: <https://datasheet.octopart.com/CA3053-Intersil-datasheet-180131636.pdf>
- Archived file SHA-256: `2EDD7BAF67EACE529B8F6E6E4E72DBAE1999BF82A48505AF3F2AE1B3D85C5ECF`
- Evidence note: This is later manufacturer literature, not proof of the production date or lot fitted by Ten-Tec; it explicitly covers the documented CA3053 and its package pinout.

## Model 249 noise blanker

The following files support the Model 249 schematic. The MC1350 archive is
contemporary Motorola literature. The MPN3404 and 2N5087 files are later
onsemi revisions of the original Motorola device families and therefore
document the parts, but not the production lots installed by Ten-Tec.

### MC1350 (IC49-1)

- File: [Motorola_MC1350_MC1350-D_1996.pdf](Motorola_MC1350_MC1350-D_1996.pdf)
- Manufacturer: Motorola, Inc.
- Document: *MC1350 Monolithic IF Amplifier*, MC1350/D, Revision 3
- Original publication: 1996
- Extracted pages: Complete five-page manufacturer device document
- Used by: Model 249, IC49-1
- Archive source: <https://w.mzentertainment.com/technical_archive/MC1350.pdf>
- Archived file SHA-256: 56A84B1A37622FAC55CD05CC6D00237A0E290F2A287C839BE7E9E96C0B873C3F

### MPN3404 (D49-1, D49-2)

- File: [onsemi_MPN3404_MPN3404-D_2006.pdf](onsemi_MPN3404_MPN3404-D_2006.pdf)
- Manufacturer: ON Semiconductor
- Document: *MPN3404 Silicon PIN Diode*, MPN3404/D, Revision 3
- Original publication: January 2006
- Extracted pages: Complete four-page manufacturer device document
- Used by: Model 249, D49-1 and D49-2
- Archive source: <https://www.onsemi.com/download/data-sheet/pdf/mpn3404-d.pdf>
- Archived file SHA-256: A9D3948D603C61F2F90E5CE06B0BC32F165466A0B5361107E6A405ED32F27B19

### 2N5087 (Q49-6, Q80-3, Q80-6)

- File: [onsemi_2N5087_2N5087-D_2013.pdf](onsemi_2N5087_2N5087-D_2013.pdf)
- Manufacturer: ON Semiconductor
- Document: *2N5087 Amplifier Transistor, PNP Silicon*, 2N5087/D, Revision 5
- Original publication: April 2013
- Extracted pages: Complete eight-page manufacturer device document
- Used by: Model 249, Q49-6; assembly 80280, Q80-3 and Q80-6
- Archive source: <https://www.onsemi.com/download/data-sheet/pdf/2n5087-d.pdf>
- Archived file SHA-256: 09F53FA5AF33D916E4A248BAD31A40C9F5F5F4148FB29242BECC91EF31420D89

### 2N3866

- File: [RCA_2N3866_File80_1974.pdf](RCA_2N3866_File80_1974.pdf)
- Manufacturer: RCA Solid State Division
- Document: *2N3866 Silicon N-P-N Overlay Transistor*, File No. 80, dated September 1974
- Original publication: *RCA RF/Microwave Devices* (1975)
- Extracted pages: PDF 69–72, printed 67–70. JEDEC TO-39, 1=E, 2=B, 3=C
- Used by: assembly 80285, Q85-3 and Q85-4
- Archive source: <https://bitsavers.trailing-edge.com/components/rca/_dataBooks/1975_RCA_RF_Microwave_Devices.pdf>
- Archived file SHA-256: 63BC03269E810A2EA5700CDA69C6A6EDBDB0EF77367F74116A70FC63B58D9192

### 1N4002

- File: [onsemi_1N4002_1N4001-D_Rev18_2024.pdf](onsemi_1N4002_1N4001-D_Rev18_2024.pdf)
- Manufacturer: onsemi
- Document: *Axial-Lead Glass Passivated Standard Recovery Rectifiers*, 1N4001/D, Rev. 18 (June 2024)
- Original publication: onsemi 1N4001/D device datasheet
- Extracted pages: PDF 1–6, including the 1N4002 ratings and case 59–10 outline
- Used by: assembly 80285, D85-1 through D85-4, and assembly 80276, D76-1 and D76-2
- Archive source: <https://www.onsemi.com/pdf/datasheet/1n4001-d.pdf>
- Archived file SHA-256: 6C326837B8136FBB35062067174DFB1DF6781751F89DEEEF765D67A0C0983DA3

### PT3647

- Used by: assembly 80285, Q85-5, and assembly 80276, Q76-1 and Q76-2
- Ten-Tec Model 540 Owner Manual PDF pages 42–43 (printed 3-26–3-27) identify the device, show its circuit terminals and provide service voltages. PDF pages 44–45 (printed 3-28–3-29) cover its use in the final amplifier.
- Contemporary and later reports attribute the PT3647 to TRW. A manufacturer datasheet and package pin numbering remain unverified.
- Contemporary reference: [CQ, March 1982, Argonaut 515 review](https://msr.zapto.org/radio/CQ-AR/1982/03%20March%201982.pdf)

### PT9784

- File: [Motorola_PT9784-PT9784A_RFDeviceData_undated.pdf](Motorola_PT9784-PT9784A_RFDeviceData_undated.pdf)
- Manufacturer: Motorola
- Document: *The RF Line — SSB Power Transistors*, PT9784 and PT9784A
- Original publication: *Motorola RF Device Data*, undated scan
- Extracted pages: PDF 1–2, printed 2-1136–2-1137, with the PT9784 Case 211-07 Style 1 package identification
- Used by: assembly 80276, Q76-3 and Q76-4
- Package pin assignment source: [Motorola Case 211-07 Style 1 outline, MRF455 data, p. 3](https://www.rigpix.com/components/mrf455.pdf)
- Archive source: <https://radio-hobby.org/uploads/datasheet/38/pt97/pt9784.pdf>
- Archived file SHA-256: FEE001358B395845E291D79D9D0607C22965EDFE42F83F194827DF27DA1275E7

### 1N748, 1N752A, and 1N756A

- File: [Motorola_1N748_SemiconductorDataLibrary_1972.pdf](Motorola_1N748_SemiconductorDataLibrary_1972.pdf)
- Manufacturer: Motorola Semiconductor Products
- Document: *1N746 through 1N759, 1N4370 through 1N4372, and their A-suffix Zener diodes*
- Original publication: *The Semiconductor Data Library*, first edition, Volume 1 (1972)
- Extracted pages: PDF 26–27, printed 1-9–1-10, including Case 51 (DO-7), cathode marking, the 1N748, 1N752, and 1N756 ratings, and the A-suffix ±5% tolerance
- Used by: assembly 80284, D84-6 (1N748); assembly 80308, D08-1 (1N752A,
  5.6 V); main chassis DEFEAT branch between assemblies 80166, 80308, and
  80279, D2 (1N756A)
- Archive source: <https://bitsavers.trailing-edge.com/components/motorola/_dataBooks/1972_Motorola_Semiconductor_Library_First_Edition_Vol1.pdf>
- Archived file SHA-256: 7E3C3800F7B6A7CC35C2BF8B961847A34A1335B1AB9F22A78AA4A567C6D7993B

### D3 ALC indicator

The Model 540 chassis drawing (PDF page 21, printed 3-4) identifies D3 as the ALC indicator LED. Its manufacturer, part number, and package are unknown.

### MJE520

- File: [Motorola_MJE520_SemiconductorTechnicalData_undated.pdf](Motorola_MJE520_SemiconductorTechnicalData_undated.pdf)
- Manufacturer: Motorola Semiconductor Products
- Document: *MJE520 Plastic Medium Power NPN Silicon Transistor*
- Original publication: Motorola Semiconductor Technical Data, undated device sheet
- Extracted pages: NRAO report PDF page 177, reproducing Motorola printed pages 3-886 and 3-887, with Case 77 Style 1 (1=E, 2=C, 3=B)
- Used by: assembly 80281, Q81-1
- Archive source: <https://library.nrao.edu/public/memos/vlba/tech/VLBATR_08C.pdf>
- Archived file SHA-256: 66B485520121A984E35EA2B0BD78295363E9937B15862BE4C8D922BE0BD72540

### MC1723CL

- File: [Motorola_MC1723CL_VoltageRegulator_undated.pdf](Motorola_MC1723CL_VoltageRegulator_undated.pdf)
- Manufacturer: Motorola
- Document: *MC1723 / MC1723C Voltage Regulator*
- Original publication: Motorola SC (Telecom), undated scan beginning at printed page 358
- Extracted pages: PDF 1–12 of the device document, including the ceramic DIP Case 632-08
- Used by: assemblies 80280 (U1) and 80281 (U81-1)
- Archive source: local project scan, also indexed by <https://www.alldatasheet.com/datasheet-pdf/pdf/167592/MOTOROLA/MC1723.html>
- Archived file SHA-256: F190104EA524173D143F7A10A544010BE15121FC2B921FB1DC737437E20B7BE5

### D4 offset tuning indicator

The chassis drawing (Model 540 manual PDF page 21, printed 3-4) shows the OT indicator LED as D4. Its part number is unknown.

## onsemi MC1496 / MC1496B

- File: [onsemi_MC1496_MC1496-D_Rev11_2025.pdf](onsemi_MC1496_MC1496-D_Rev11_2025.pdf)
- Manufacturer: onsemi
- Document: *Balanced Modulators/Demodulators*
- Original publication: MC1496/D, September 2025, revision 11
- Pages archived: PDF pages 1–18, including the P-suffix PDIP pinout and package information
- Used by: assemblies 80287 and 80289
- Archive source: local project copy of the [onsemi datasheet](https://www.onsemi.com/download/data-sheet/pdf/mc1496-d.pdf)
- Archived file SHA-256: BEC0FE2FB464D1AC7491BFA913AC5E451B917E6D327BC2CA857CCDFD44DEDF1C

## 80289 VFO

### Motorola 2N5486

- File: [Motorola_2N5486_2N5484-D_1997.pdf](Motorola_2N5486_2N5484-D_1997.pdf)
- Manufacturer: Motorola Semiconductor Products
- Document: *JFET VHF/UHF Amplifiers, N-Channel — Depletion*
- Original publication: Motorola document 2N5484/D, 1997
- Pages archived: Device pages 1–8, including the lead assignment and Case 29-04 outline. TO-92 style 5 uses pin 1 for drain, 2 for source, and 3 for gate.
- Used by: assembly 80289, Q89-1 and Q89-3
- Archive source: [Motorola document scan](https://radiotovar.kz/pdf/49627.pdf)
- Archived file SHA-256: 0C52AEBFA7E5466DBB3C4827A4C1E27521841AD55DF3EB45363FABB458986EE4

### Motorola MV2201

- File: [Motorola_MV2201_DiscreteSemiconductorData_1974.pdf](Motorola_MV2201_DiscreteSemiconductorData_1974.pdf)
- Manufacturer: Motorola Semiconductor Products
- Document: *MV2201, MV2203, MV2205, MV2209 — AFC Silicon Epicap Diodes*
- Original publication: *Motorola Semiconductor Data Library*, Series A, Volume 3, 1974
- Extracted pages: Source PDF pages 1446–1447 / printed pages 1429–1430. Case 182-02 style 1 uses pin 1 for anode and pin 2 for cathode.
- Used by: assembly 80289, D89-2 and D89-3
- Archive source: [Motorola data book scan](https://bitsavers.trailing-edge.com/components/motorola/_dataBooks/1974_Motorola_Discrete_Semiconductor_Series_A_Vol3_Non-Registered_Type_Numbers.pdf)
- Archived file SHA-256: 04AFC4B7410CAD1B4779F8877C91444C0BC71403A10F2DBCD19B2E6879342763

## Central Semiconductor 2N3508

- File: [Central_2N3508_SmallSignalTransistors_undated.pdf](Central_2N3508_SmallSignalTransistors_undated.pdf)
- Manufacturer: Central Semiconductor
- Document: *Small Signal Transistors*, TO-46 Case
- Original publication: Central Semiconductor catalog, printed page 68, undated
- Pages archived: one catalog page covering the 2N3508
- Used by: retained reference without an assigned assembly
- Archive source: local project copy of [Central Semiconductor catalog page 68](https://my.centralsemi.com/datasheets/LSSGP068.PDF#page=1)
- Archived file SHA-256: 728E16AFE64DEDC645C849A1C582B73263990222F825F59337846E8DC6ADF783
