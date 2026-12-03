# What a conforming architecture description adds

The clause 6 requirements of ISO/IEC/IEEE 42010:2022 that Reparo's light application drops. An AD
that claims conformance meets all of them (clause 4, case 1), plus clause 8 for each viewpoint it
includes (6.6). Paraphrased; read the clause before relying on a line.

| Clause | The AD must | Under the light application |
| --- | --- | --- |
| 6.1 | Identify the EoI and its expected environment; state the AD's own purpose; carry identifying information (date, status, authors, history). | The SRS identifies Reparo and its actors. No AD purpose is stated. |
| 6.2 | Identify the stakeholders whose concerns are fundamental to the architecture. State the limits that kept it from addressing some stakeholders or considerations. Explain non-conformances. | Stakeholders appear per viewpoint only. |
| 6.3 | Identify stakeholder perspectives, who holds each, and the concerns each yields. | Not done. |
| 6.4 | Identify the concerns, and associate each with the stakeholders who hold it. | Per viewpoint only. |
| 6.5 | Identify the aspects, and associate each with its concerns. | Per viewpoint only. |
| 6.6 | Include or reference every viewpoint used, versioned and specified per clause 8. Every identified concern is framed by a viewpoint; every perspective is tied to the viewpoints that cover it. | Viewpoints are included. Coverage of an AD-wide concern list can't be shown without the list. |
| 6.7 | Include one or more views per viewpoint. Every identified concern, perspective and aspect is addressed by a view. | Views are included; coverage is shown per viewpoint only. |
| 6.8 | Compose each view of versioned view components, each naming its model kind or carrying a legend. | Kept, through the viewpoint block. |
| 6.9.1 | Record known inconsistencies. Should analyse the consistency of views and components. | Known inconsistencies are recorded; no analysis. |
| 6.9.2 | Include or reference a list of correspondences, each with its participants, its method and the ADs involved. | Kept: the correspondence list after the views. |
| 6.9.3 | Include or reference each correspondence method that applies, and record whether it holds or its violations. | Kept: stated in the viewpoints, judged in the list. |
| 6.10.1 | Record the decisions essential to the architecture. Should record rejected alternatives. | ADRs in home's and this repo's `docs/adr/`, outside the specs. |
| 6.10.2 | Give the rationale for each essential decision. Should give one for each viewpoint, ADF and ADL chosen, and for the AD's limits. | Not done for the viewpoints. |

Clause 6 uses "include or reference" throughout, so a conforming AD can be a thin document that
points at the SRS's views, the ADRs and the glossary. A correspondence can relate elements of
different ADs (6.9.2), and a view component can sit in more than one view (6.8), so views moved
into a separate AD stay linkable from the SRS.

An AD may also adhere to an ADF (7.1). Reparo uses none: C4 and UML serve as model kinds here.
