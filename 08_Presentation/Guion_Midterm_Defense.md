# Guion — Midterm defense (10 minutos)

Curso: Métodos de Investigación e Integridad Científica en IA y Tecnologías Avanzadas (Dra. Loveleen Gaur) · UNMSM, Doctorado en Deep Tech · 20/12/2026

Edgar Aldair Quispe Huaman — *An AI multi-agent system to improve the management of mining environmental complaints in Peru, 2026–2027*

Se expone en inglés. Al lado va la traducción al español. Total: 985 palabras en inglés; a 135 palabras por minuto son unos 7,3 minutos de lectura; con pausas y cambios de diapositiva, cerca de 9 minutos, lo que deja margen dentro de los 10. El texto es el mismo de las notas del orador de cada diapositiva.

| # | Diapositiva | Componente | Tiempo aprox. |
|---|---|---|---|
| 1 | An AI multi-agent system to improve the management of mining environmental complaints in Peru, 2026–2027 | Midterm defense | 25 s (min 0:00) |
| 2 | Mining complaints reach the State, but too few reach a solution | C1 | 48 s (min 0:25) |
| 3 | Design Science governs, and it wins the method-fit matrix | C1–C2 | 49 s (min 1:13) |
| 4 | Four agents propose; a person decides | C2 | 50 s (min 2:02) |
| 5 | 240 records from 6 databases; 83 go to full text | C3 | 66 s (min 2:52) |
| 6 | Five gaps the review must confirm | C3 | 39 s (min 3:58) |
| 7 | Audit of Magesh et al. (2025): legal RAG tools still hallucinate | C4 | 57 s (min 4:37) |
| 8 | Rerunnable from open data: a fair pilot, and an agent above baseline | C4 | 60 s (min 5:34) |
| 9 | A person stays in control of every decision | C5 | 43 s (min 6:34) |

## 1. An AI multi-agent system to improve the management of mining environmental complaints in Peru, 2026–2027
*Midterm defense · Research Methods and Scientific Integrity in AI* · 57 palabras · ~25 s

**EN**

Good morning. My name is Edgar Aldair Quispe Huaman. Today I present my doctoral protocol: an AI multi-agent system to improve how Peru manages environmental complaints about mining, from the moment a citizen files one until it is closed. I will cover the problem and my question, the paradigm and method, the systematic review, reproducibility, and ethics.

**ES**

Buenos días. Mi nombre es Edgar Aldair Quispe Huaman. Hoy presento mi protocolo doctoral: un sistema multiagente de inteligencia artificial para mejorar cómo el Perú gestiona las denuncias ambientales sobre minería, desde que un ciudadano la presenta hasta que se cierra. Voy a cubrir el problema y mi pregunta, el paradigma y el método, la revisión sistemática, la reproducibilidad y la ética.

## 2. Mining complaints reach the State, but too few reach a solution
*C1 · Problem and research question* · 109 palabras · ~48 s

**EN**

In Peru, citizens report environmental harm through SINADA, run by OEFA. Between 2019 and 2024 there were almost two thousand mining complaints, up 64 percent. In 85 percent of them the competent agency is not OEFA but a regional government or several agencies. And when a complaint is transferred, only 23.5 percent are closed, against 41 percent when OEFA handles it. So the bottleneck is not detecting the harm, it is getting the complaint to the right agency and following it until it closes. My question is: to what extent does an AI multi-agent system improve the management of these complaints? I test three hypotheses: identification, timeliness and follow-up.

**ES**

En el Perú, los ciudadanos denuncian daños ambientales mediante el SINADA, que administra el OEFA. Entre 2019 y 2024 hubo casi dos mil denuncias mineras, con un aumento de 64 %. En el 85 % de ellas la entidad competente no es el OEFA, sino un gobierno regional o varias entidades. Y cuando la denuncia se traslada, solo se cierra el 23,5 %, frente al 41 % cuando la atiende el OEFA. Entonces el cuello de botella no es detectar el daño, sino que la denuncia llegue a la entidad correcta y se siga hasta cerrarse. Mi pregunta es: ¿en qué medida un sistema multiagente de IA mejora la gestión de estas denuncias? Pongo a prueba tres hipótesis: identificación, oportunidad y seguimiento.

## 3. Design Science governs, and it wins the method-fit matrix
*C1–C2 · Paradigm and method-fit matrix* · 111 palabras · ~49 s

**EN**

My governing paradigm is Design Science, because my contribution is an artifact: the multi-agent system and its design principles. Positivist experiments are only the rigor cycle. I reject interpretivism because my outcome is measurable, and mixed methods because the qualitative part would be added on top, not integrated. I compared three methods with the E-D-F-C-V matrix. The case study of one regional government is eliminated by the gate rule, because it would describe one office without building a solution. The observational study scores 3.75: cheap, but it only describes the current process. Design Science wins with 4.25; its weak point is data, because complaint texts depend on an agreement with OEFA.

**ES**

Mi paradigma rector es Design Science, porque mi contribución es un artefacto: el sistema multiagente y sus principios de diseño. Los experimentos positivistas son solo el ciclo de rigor. Rechazo el interpretativismo porque mi resultado es medible, y los métodos mixtos porque la parte cualitativa quedaría añadida, no integrada. Comparé tres métodos con la matriz E-D-F-C-V. El estudio de caso de un gobierno regional queda eliminado por la regla de corte, porque describiría una oficina sin construir una solución. El estudio observacional obtiene 3,75: es barato, pero solo describe el proceso actual. Design Science gana con 4,25; su punto débil son los datos, porque los textos de las denuncias dependen de un convenio con el OEFA.

## 4. Four agents propose; a person decides
*C2 · Artifact and evaluation design* · 112 palabras · ~50 s

**EN**

The artifact has four agents coordinated by an orchestrator. Intake structures the complaint. Competence proposes the competent agency, citing only the norms in force on the date of the facts, and abstains when the evidence is weak. Attention prioritizes the case and drafts the transfer letter. Follow-up raises alerts and proposes closure, the role OSPA does manually today. No agent executes anything: an official approves every proposal, and the models run locally. I evaluate it in three steps, from controlled to real: a benchmark of at least 500 labelled complaints, standardized cases with 50 officials, and a stepped-wedge pilot in 10 regional governments, where everyone gets the system but at randomized times.

**ES**

El artefacto tiene cuatro agentes coordinados por un orquestador. Recepción estructura la denuncia. Competencia propone la entidad competente, citando solo las normas vigentes en la fecha de los hechos, y se abstiene cuando la evidencia es débil. Atención prioriza el caso y redacta el oficio de traslado. Seguimiento emite alertas y propone el cierre, el rol que hoy el OSPA hace a mano. Ningún agente ejecuta nada: un funcionario aprueba cada propuesta, y los modelos corren en servidores locales. Lo evalúo en tres pasos, de lo controlado a lo real: un benchmark de al menos 500 denuncias etiquetadas, casos estandarizados con 50 funcionarios, y un piloto escalonado en 10 gobiernos regionales, donde todos reciben el sistema pero en momentos sorteados.

## 5. 240 records from 6 databases; 83 go to full text
*C3 · Systematic review · PRISMA 2020 preliminary run* · 149 palabras · ~66 s

**EN**

My systematic review follows PRISMA 2020. It asks how AI systems have been designed and evaluated to route and follow up citizen complaints, and how they handle the law in force. I ran four query blocks in six databases: complaint routing, law in force, environmental enforcement, and multi-agent systems in the public sector. That gave 240 records, 40 per database. After removing 32 duplicates I screened 208 titles and abstracts and excluded 125, mostly because they did not evaluate a system or were outside the question. 83 records go to full-text eligibility, which two reviewers will assess. Two findings appear already: SciELO returned no evaluated system in Latin America, and most enforcement studies use satellite images or econometrics, not text. This is a preliminary run with the first ten records per query; the final search adds Scopus and Web of Science, and every decision is logged in the repository.

**ES**

Mi revisión sistemática sigue PRISMA 2020. Pregunta cómo se han diseñado y evaluado los sistemas de IA para derivar y dar seguimiento a denuncias ciudadanas, y cómo manejan la norma vigente. Ejecuté cuatro bloques de búsqueda en seis bases de datos: derivación de denuncias, norma vigente, fiscalización ambiental y sistemas multiagente en el sector público. Eso dio 240 registros, 40 por base. Tras eliminar 32 duplicados revisé 208 títulos y resúmenes y excluí 125, sobre todo porque no evaluaban un sistema o estaban fuera de la pregunta. 83 registros pasan a la elegibilidad por texto completo, que evaluarán dos revisores. Ya aparecen dos hallazgos: SciELO no devolvió ningún sistema evaluado en América Latina, y la mayoría de estudios de fiscalización usan imágenes satelitales o econometría, no texto. Es una corrida preliminar con los diez primeros registros por consulta; la búsqueda final agrega Scopus y Web of Science, y cada decisión queda registrada en el repositorio.

## 6. Five gaps the review must confirm
*C3 · Gap analysis* · 87 palabras · ~39 s

**EN**

I identify five gaps for the review to confirm. First, evidence on technology and state capacity, from Colombia and Brazil, targets detecting the harm; I target the handling of the complaint. Second, complaint classifiers are evaluated offline, with accuracy; I measure outcomes in the field. Third, legal RAG tools still fail to retrieve the law in force; my retrieval is filtered by validity dates. Fourth, models stop at routing; my agents link routing to follow-up. And fifth, I found no experiments in subnational agencies of developing countries.

**ES**

Identifico cinco brechas que la revisión debe confirmar. Primera, la evidencia sobre tecnología y capacidad estatal, de Colombia y Brasil, apunta a detectar el daño; yo apunto a la gestión de la denuncia. Segunda, los clasificadores de denuncias se evalúan fuera de línea, con exactitud; yo mido resultados en campo. Tercera, las herramientas jurídicas con RAG todavía fallan al recuperar la norma vigente; mi recuperación se filtra por fechas de vigencia. Cuarta, los modelos terminan en la derivación; mis agentes conectan la derivación con el seguimiento. Y quinta, no encontré experimentos en entidades subnacionales de países en desarrollo.

## 7. Audit of Magesh et al. (2025): legal RAG tools still hallucinate
*C4 · Reproducibility audit* · 129 palabras · ~57 s

**EN**

I audited Magesh and colleagues, 2025, in the Journal of Empirical Legal Studies, the closest reference to my competence agent. It is the first preregistered evaluation of commercial legal tools with RAG: each one hallucinates in at least 17 percent of queries. I found five threats. The tools are closed and vendors update them, so the results cannot be rerun. Correctness is judged manually, so agreement between raters matters. Refusals change accuracy depending on how they are counted. It covers US case law in English, not Peruvian norms in Spanish. And legal answers depend on the date of the query. I adopt its good practices, preregistration, a released query set and a hallucination typology, and I will rerun its protocol on open-weight local models with fixed versions and seeds.

**ES**

Audité el artículo de Magesh y colegas, de 2025, en el Journal of Empirical Legal Studies, la referencia más cercana a mi agente de competencia. Es la primera evaluación preregistrada de herramientas jurídicas comerciales con RAG: cada una alucina en al menos el 17 % de las consultas. Encontré cinco amenazas. Las herramientas son cerradas y los proveedores las actualizan, así que los resultados no se pueden repetir. La corrección se juzga a mano, así que importa la concordancia entre evaluadores. Las negativas a responder cambian la exactitud según cómo se cuenten. Cubre jurisprudencia de Estados Unidos en inglés, no normas peruanas en español. Y las respuestas jurídicas dependen de la fecha de la consulta. Adopto sus buenas prácticas, preregistro, consultas publicadas y una tipología de alucinaciones, y repetiré su protocolo con modelos locales de pesos abiertos, con versiones y semillas fijas.

## 8. Rerunnable from open data: a fair pilot, and an agent above baseline
*C4 · Reproducible baseline and first agent run* · 134 palabras · ~60 s

**EN**

This part I can already reproduce from SINADA open data, with a frozen snapshot and scripts that run end to end. Complaints are concentrated, with a Gini of 0.42, so I selected 10 regional governments with Jenks breaks. They have complaints in almost every quarter, and their baseline closure rate is the same as the rest, 24.0 versus 22.8 percent, p equal to 0.78, so the pilot is not biased toward better performers. The first competence agent, using only structured fields, is right 66 percent of the time against 54 for the majority baseline. And it can abstain: answering only its 40 percent most confident cases, accuracy rises to 79 percent, and the rest go to an official. Its limit: it rarely recognises direct OEFA competence, so the next version needs the complaint text.

**ES**

Esta parte ya la puedo reproducir con los datos abiertos del SINADA, con una copia congelada y scripts que corren de principio a fin. Las denuncias están concentradas, con un Gini de 0,42, así que seleccioné 10 gobiernos regionales con cortes de Jenks. Tienen denuncias en casi todos los trimestres, y su tasa de cierre en la línea base es igual a la del resto, 24,0 frente a 22,8 %, con p igual a 0,78, así que el piloto no favorece a los de mejor desempeño. El primer agente de competencia, solo con campos estructurados, acierta el 66 % de las veces, frente al 54 % de la línea base. Y puede abstenerse: si responde solo el 40 % de casos en que tiene más certeza, la exactitud sube a 79 %, y el resto pasa a un funcionario. Su límite: casi no reconoce la competencia directa del OEFA, así que la siguiente versión necesita el texto de la denuncia.

## 9. A person stays in control of every decision
*C5 · Ethics, tension and commitment* · 97 palabras · ~43 s

**EN**

On ethics: complainants are anonymized under Law 29733, officials give informed consent, a person approves every proposal, and I follow Law 31814 on artificial intelligence and the CONCYTEC integrity code. My main tension is volume: each regional government receives few mining complaints per month, so the standardized cases will carry most of the causal evidence, and the complaint texts depend on an agreement with OEFA. My commitment: I will use Design Science with a stepped-wedge experimental evaluation, and I reject the single-site case study because it would describe one office without producing a transferable artifact. Thank you.

**ES**

En ética: los denunciantes se anonimizan según la Ley 29733, los funcionarios dan su consentimiento informado, una persona aprueba cada propuesta, y sigo la Ley 31814 sobre inteligencia artificial y el código de integridad del CONCYTEC. Mi principal tensión es el volumen: cada gobierno regional recibe pocas denuncias mineras al mes, así que los casos estandarizados cargarán la mayor parte de la evidencia causal, y los textos de las denuncias dependen de un convenio con el OEFA. Mi compromiso: usaré Design Science con una evaluación experimental escalonada, y rechazo el estudio de caso de un solo sitio porque describiría una oficina sin producir un artefacto transferible. Gracias.

## Preguntas probables y respuesta corta

- **Why not a case study?** It fails the gate rule: epistemological fit 2, because it would describe one office without building a transferable artifact.
- **Why are your figures different from earlier versions?** They were recomputed from SINADA open data with a frozen snapshot; the earlier exploratory figures (23.8%; 24.4% vs 23.3%) could not be reproduced and are documented in the audit.
- **Is 240 records enough for a doctoral review?** This is a preliminary run of the first 10 records per query and database to test the strings; the final search runs the full strings in each database plus Scopus and Web of Science.
- **What if the agent is wrong?** It never executes: every proposal waits for an official, and it abstains when its confidence is low.
