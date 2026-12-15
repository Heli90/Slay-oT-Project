# Slay-oT-Project !

# Concept
Analyse du comportement des étudiants à leur bureau pour leur fournir des données sur leurs habitudes et leur environnement pour les aider à l'améliorer.

## Capteurs
- Caméra de l'ordinateur (posture, inclinaison des épaules, clignement des yeux, temps d'écran)
- Capteurs de pression (chaise / tapis sous le clavier)
- Capteurs du smartphone (téléphone, bruit ambiant, hydratation, déplacement, sommeil)
- Logiciels desktop/mobile utilisés comme sources de données (temps d'écran, pauses)

## Récolte et utilisation des données
Application qui récolte les données des différents capteurs. Un algorithme les traites pour déduire des conseils d'amélioration. L'application fournit finalement à l'utilisateur deux pages : une du pure statistiques et une de conseil. 

Data mining pipeline (detail in the Technical Design section):
1. capture (on-device agents: camera, phone sensors, desktop usage tracking)
2. ingest (edge agent buffers and sends the data over the network to the platform)
3. store (time-series data on the IoT platform)
4. analyze (deterministic rules first, then per-user habit models / anomaly detection to learn each student's baseline)
5. advise (personalized recommendations via notifications, a dashboard and a dedicated advice page)


# préparation présentation 8 décembre

## global analysys why it could be important
- Millions of students over the world, many spending hours behind their computers.
- Impact on health: prolonged sitting and poor desk posture are associated with musculoskeletal disorders (neck and back pain, rounded shoulders), digital eye strain, and worse sleep quality when late-night screen use pushes bedtime back. Sedentary behavior is also linked to cardiovascular risk.
- Impact on performance and focus: screen time without breaks and fragmented attention reduce concentration and memory consolidation; regular micro-breaks are shown to restore attention.
- Personal benefit: turning raw sensor data into personalized advice helps each student correct their own habits (posture, breaks, hydration, sleep, screen balance).
- Global / research benefit: anonymized and aggregated habits give a broader picture of how students actually work, which can inform universities (ergonomics, room design) and wellbeing programs.

## explain exactly what we want to do
use of differents sensors to collect data on a student's posture and focus while working, to then provide advises   
posture : camera of laptop, pressure sensors in the chair --> suggestions on how to seat better.   
movement : movement/pressure sensors --> regular reminders to move if it's not the case.     
eyesight : camera --> recommandations to unfocus (look away from the laptop) once in a while.   
focus : camera and movement sensors --> learn about your attention span (when you unfocus/fall asleep, when you move around a lot) and advises you breaks when you need them.    
wrists conforts : a carpet that detects touch under the computer --> evaluates the position of your wrists and tells you what to change.    

## the role of each person
4 members : Jeanne HARTWEG, Gabriel VALENTE, Louis DUGRÉ, Hélias GODARD--DELONGEAS (role 2)

The roles :
- (Role 1) Respo sensors : choice of the sensors and data sending — **Jeanne HARTWEG**
- (Role 2) Respo Platform and Thingsboard : test and simulations of the architecture — **Hélias GODARD--DELONGEAS**
- (Role 3) Respo Data and algorithm : implementation of algorithm(s) to turn the data into statitics and advices for the user — **Gabriel VALENTE**
- (Role 4) Respo Software and coordination : construction of the site / app — **Louis DUGRÉ**

What everyone must do : 
- assess security and RGPD issues inherent to each role;
- help redacting report and coordinate with the others


## technical design

| Elements | Ideas | Issues / Choices to make |
| --- | --- | --- |
| Sensors | Computer Camera, Pressure sensors (chair / wrist carpet), phone sensors (noise, movement, hydration reminders), temperature sensor | On-device vs cloud processing to protect privacy (video must never leave the device) ; which exact pressure sensor / mat to buy ; sampling rates per signal |
| Communication | Wi-Fi for the laptop and phone to the gateway ; BLE for short-range peripherals (pressure mat, wearables) ; IPv6/6LoWPAN if we add dedicated hardware | Bandwidth and latency budget vs camera data size ; which gateway device ; do we stream or batch-upload |
| Plateform | Thingsboard (self-hosted) : device registry, time-series storage, rules engine, dashboards | Cloud-based vs local broker ; MQTT topics and data model ; retention policy |
| Analysis | Two stages : (1) deterministic rules (posture thresholds, blink rate, break ratios, screen time) ; (2) per-user baseline models and anomaly detection to learn habits over time ; recommendations engine mapping findings to advice | Simple threshold rules vs ML model ; where inference runs (edge vs cloud) ; how to validate advice quality without ground truth |
| Software | Desktop app (data agent + dashboard) + web dashboard ; phone app as a sensor and notification channel | Electron vs native ; notifications vs in-app advice ; account linkage across devices |

Required elements of the project (per the project definition) :
- **Actuation** : real-time reminders and notifications (move, look away from the screen, drink water, take a break) driven by the collected data, plus adjustable environment (light/noise warnings).
- **Visualization** : online dashboard (personal statistics page + advice page, and a centralized aggregated view) built on Thingsboard and our own web app.
- **Data treatment** : the analysis pipeline above — rules first, then learning-based habit models per user.

### 6-layer architecture mapping
| Layer | Our implementation |
| --- | --- |
| 1. Sensing | Camera, pressure sensors, phone sensors (noise, motion), temperature, software usage trackers |
| 2. Processing | On-device agents : feature extraction (pose landmarks, blink count, break detection) instead of raw streaming |
| 3. Communication | Wi-Fi / IPv6 LAN from devices to gateway ; BLE for peripherals |
| 4. Middleware | Thingsboard : MQTT broker, device management, time-series DB, rules engine |
| 5. Application | Recommendation engine (rules + habit models), notification service |
| 6. Presence / Business | Personal dashboards, advice pages, centralized aggregated (anonymized) view |

### Technology choices — detailed justification

**Communication : Wi-Fi (IEEE 802.11) + MQTT over TCP, BLE for peripherals**
- Bandwidth math: our uplink is ~1 KB/min of derived metrics per student ≈ 133 bits/s. Even 100 students batching at once is ~13.3 kbit/s — 0.013 % of a 100 Mbit/s Wi-Fi link, and ~0.007 % of a typical 200 Mbit/s home broadband. Wi-Fi has orders of magnitude of headroom, so no congestion risk.
- Why NOT stream video: raw 720p H.264 needs ~2 Mbit/s per camera ≈ 121 MB/hour. Streaming would multiply our storage need by ~100 000× versus sending only derived metrics, and would break our privacy constraint. Hence edge processing.
- Why NOT LoRaWAN: LoRaWAN's practical uplink budget is at most a few hundred bytes per hour per device under EU duty-cycle rules (max 1 % at SF7, less at higher spreading factors), with hourly latency. Our posture/break actuation needs sub-minute feedback, which LoRaWAN cannot guarantee. It is suited to sparse environmental telemetry, not to a live feedback loop.
- MQTT vs alternatives: MQTT v3.1.1 fixed header is only 2 bytes + topic; with QoS 1 (exactly-once) a telemetry message costs ~30–60 bytes vs ~600+ bytes for an equivalent HTTPS POST (TCP + TLS handshakes + long headers). MQTT is push-based (no polling) and is the native protocol of ThingsBoard, giving a standard topic tree (`v1/devices/me/telemetry`).
- BLE for the pressure mat / wearables: BLE advertising consumes on the order of microampere-average current vs milliampere-level for Wi-Fi, which is what allows a battery peripheral to reach our 7-day SLA. Short range (mat is < 2 m from the laptop) is not a problem.
- IPv6/6LoWPAN consideration: we keep the architecture IPv6-ready (ThingsBoard speaks CoAP/UDP natively), but we do NOT need 6LoWPAN mesh hardware because every data source is already an IP-capable device (laptop, phone). Adding a mesh would increase cost and failure points without benefit — a documented choice, not an omission.

**Edge processing : on-device pose estimation (MediaPipe / OpenPose-class models)**
- Requirement: compute posture angle, shoulder inclination and blink rate from camera frames without ever uploading video (privacy SLA).
- Feasibility math: a lightweight pose model ( BlazePose-class, ~3 M parameters) runs at 15–30 fps on a modern CPU; we only need ~1 pose per second, so a single laptop core at a fraction of its capacity suffices. Blink detection runs on the same landmark stream (Eye Aspect Ratio method), so no second model is needed.
- Output size: one posture record = a few floats (angles + confidence + timestamp) ≈ 30–60 bytes; at 1 Hz that is ≤ 3.6 MB/hour raw, and we aggregate to 1 value/minute for storage → consistent with the 1 KB/min budget above.
- Fallback: if a machine is too weak for pose estimation, we degrade gracefully to pressure-sensor-only posture inference (coarser but still functional).

**Platform : self-hosted ThingsBoard CE**
- Requirements: device registry, time-series storage, rules engine for actuation triggers, role-based dashboards, MQTT broker — all in one open-source package. A broker alone (Mosquitto) + Grafana + InfluxDB would need us to write and glue the device management, alerting and multi-tenant pieces ourselves.
- Sizing math: PostgreSQL + JVM comfortably run on a 2 vCPU / 4 GB VM; at ~1 KB/min/student, 50 students generate ~50 kB/min ≈ 2.6 GB/year — well within a single small instance. Retention policy: raw 1 Hz for 7 days (debugging), 1-min aggregates forever.
- Why self-hosted: GDPR — health-adjacent data stays on an instance we control (EU-hostable), with user export/delete via the REST API. Cloud ThingsBoard would complicate the data-residency story for zero benefit at our scale.

**Actuation channel : OS notifications + ThingsBoard rule-chain alarms**
- Latency path: detection happens on-device (edge), so a posture/break reminder is a local notification — end-to-end well under our 500 ms SLA even on congested Wi-Fi (the loop never crosses the network).
- Server-side rules (e.g. "no break for 90 min" computed from aggregates) use ThingsBoard's rule engine → alarm → push/email; this path tolerates seconds of latency, which matches the non-urgent nature of those advice messages.
- Phone notifications (hydration, bedtime) come from the phone agent itself for the same latency reason.

**Analysis : deterministic rules first, then per-user statistical models**
- Stage 1 (rules): industry reference ergonomics give us documented thresholds — e.g. the 20-20-20 rule for eye strain (every 20 min, look 20 ft away for 20 s), WHO physical-activity guidance on limiting sedentary time, ISO 9241-5 workstation setup for posture angles. Thresholds are transparent, testable and debuggable.
- Stage 2 (learning): per-user baseline models (rolling mean/variance per metric + anomaly detection) to tell "this student's normal" from "this student deviating", because a single global threshold misjudges different body types and baselines. Simple statistics (z-scores, EWMA) are chosen over deep learning: they train online on a laptop, need no GPU, and are explainable — matching our "advice must be trustworthy" requirement.
- Validation: session replays (re-run recorded feature streams through the rules) + small user studies to measure whether advice is accepted and followed; no medical ground truth exists, so we evaluate acceptance, not diagnosis accuracy.

### SLA / hard constraints (our own targets)
- Latency for real-time actuation (posture/break reminders) : **< 500 ms** from detection to notification — actuation is local, so this is comfortably achievable.
- Camera video : **never leaves the device**; only derived metrics (posture angle, blink rate, screen-time counters) are sent, keeping uplink to a few KB per minute.
- Battery / power : phone and laptop are mains/battery powered already; no dedicated always-on sensor may drain a peripheral below **7 days** of use.
- Privacy : all data pseudonymized, stored on a self-hosted instance, exportable and deletable by the user (GDPR).
- Storage estimate : ~1 KB of derived metrics per minute per student → ~430 MB/year/student, well within a self-hosted Thingsboard.

## business model (company study case)
Position the project as a modular wellbeing ecosystem — customers buy only the parts they need, with a natural upsell path :

Modules :
- **Camera module** (software only) : posture, eyesight and focus analytics on the existing laptop — free entry point.
- **Chair pressure kit** (hardware + analytics) : premium posture add-on with the pressure mat.
- **Phone companion** : hydration, ambient noise, sleep proxy, reminders — freemium.
- **Dashboards & advice engine** : the data mining pipeline and personalized recommendations — the core subscription.
- **Cohort analytics** : anonymized, aggregated view for institutions.

Customers & revenue streams :
- B2C students : freemium (free camera + phone app; ~€3–5/month for advice engine and history).
- B2B2C universities : per-seat licensing for student wellbeing programs (~€2–4/student/year) with cohort dashboards.
- B2B companies : remote-work ergonomics and productivity angle, fleet deployment.
- Hardware margin on the pressure kit ; software carries the recurring revenue.
- Opt-in, GDPR-compliant anonymized research data as a complementary stream.

Why it can work :
- Adjacent markets prove willingness to pay (ergonomic gear, meditation apps, screen-time tools).
- Students already own every sensor → near-zero customer acquisition cost for the core product.
- Self-hosted platform lowers cloud costs and solves data residency at the same time.
- Network effects : cohort benchmarks make the product more valuable with each additional user.
- Honest limit : health-adjacent — we sell wellbeing advice, never medical claims.

## plan for the next 2 months
1) until 14 December --> Assume an creative IoT application, and do a background study on the importance of your selected topic
2) until 4 January --> Design its own, most suitable IoT architecture using the 6-layer design.
3) until 25 January --> Perform various tests (Theoretically or quantitatively) through comparison to JUSTIFY that this is a good architecture
4) until 2 February --> Do a self-limitation analysis to understand that there is never a one-size-fits-all solution.

More detailed per-milestone plan :

### Milestone 1 — Proposal & background study (now → 14 December)
- Submit this project definition (done with the 8 December proposal).
- Jeanne : survey candidate sensors (camera-based pose estimation libs, pressure mats, phone APIs) and shortlist 2-3.
- Hélias : install a self-hosted Thingsboard instance, connect one simulated device, learn MQTT data model.
- Gabriel : literature review on posture/blink/break detection methods; decide rules-first vs ML-first.
- Louis : wireframe the desktop app and dashboard (statistics page + advice page).
- All : write the background-study part of the report (why student wellbeing monitoring matters).

### Milestone 2 — Architecture design, 6 layers (→ 4 January)
- Jeanne : order/prepare the physical sensors; define the data format each sensor emits.
- Hélias : complete the Thingsboard data model (devices, telemetry, rules) ; document the 6-layer design.
- Gabriel : implement the first deterministic rules (posture angle thresholds, blink rate, break detection).
- Louis : build the data-agent skeleton on one machine (screen time + camera features) publishing to MQTT.
- All : define the SLA numbers (latency, privacy, battery) and the GDPR/security section.

### Milestone 3 — Tests & justification (→ 25 January)
- Jeanne : bench the sensors (detection accuracy, sampling rate, power draw) with measured numbers.
- Hélias : compare architectures (cloud Thingsboard vs local broker vs edge-first) on latency, bandwidth, cost ; quantitative comparison table.
- Gabriel : evaluate advice quality (session replays, user tests) ; tune thresholds ; prototype one learning model.
- Louis : integrate agent + dashboard end-to-end ; demo a partial pipeline (camera → posture metric → notification).
- All : start the final report ; prepare the 20-minute demo script.

### Milestone 4 — Self-limitation analysis & demo (→ 2 February)
- All : write the self-limitation analysis (what the solution cannot do : one desk setup only, no medical diagnosis, camera privacy limits, sensor drift, cost, dependency on user compliance...).
- Jeanne : prepare the physical demo setup (chair sensor + laptop camera).
- Hélias : freeze the platform configuration for the demo ; record a fallback video in case of network issues.
- Gabriel : make sure the advice pipeline works live on fresh data.
- Louis : rehearse the 20-minute presentation and demo ; define future goals (mobile app, more sensors, cohort view).

Final report due **16 February 2027** : detailed information on all aspects above, improvements made since the 8 December proposal and the 2 February demo, and a demo of the working prototype.

# Actual project starts now
## What we need from the teacher 
2 cameras

sensors : cameras, pressure sensors (velostat)

warning : using pressure sensors means using a raspberry pi

## What we will measure 
camera to watch the eyes/ the head posture -> blink rate, eye focusing/unfocusing, redudancy for the spine/neck position,   
camera to watch the legs/ feet -> how long since the last significant movement, position of the legs (some are hurtful)  
camera to watch the posture from the side -> curvature of the back/spine/neck  
pressure sensors on the chair -> where do we seat on the chair, for how long, redundancy for last movement  
pressure sensors on the desk surface (for the wrist) -> gives informations about where we put our wrist on the table, can it gives us informations about our wrist ? position/orientation

