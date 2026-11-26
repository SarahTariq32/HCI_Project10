# Teacher requirements checklist

Source is the teacher’s *HCI Development Projects Guide for Final-Year BSSE Students*, common lifecycle, extra artifact instructions, Project 10, marking guide and final submission checklist. This table tracks evidence for the individual project. “Planned” indicates a target file or feature. The listed Jira epics already exist.

| Guide requirement | Planned file or working evidence | Status |
|---|---|---|
| Register the selected project on a first-come basis | Student verifies registration | Student action |
| Create Jira and add team members and teacher | Existing individual Jira project and membership settings | Jira and six epics reported created. Teacher access unverified |
| 8–10 target-user interviews or surveys | Consented notes, participant counts and recruitment criteria in `evaluation/private/` | Unmet. See participant gap |
| Observe current task | Consented observation notes and linked as-is task analysis | Unmet. See participant gap |
| Problem statement, empathy maps, then 2–3 personas | `research/evidence.md`, `research/as-is.md` | Provisional artifacts ready. Primary research unmet |
| As-is journeys with emotions and pain points and hierarchical task analysis | `research/as-is.md` | Ready. User testing pending where applicable |
| User stories, functional and non-functional requirements, must/should/could | `requirements/specification.md` with acceptance tests | Ready. User testing pending where applicable |
| To-be task model and trace stories/requirements to needs and tasks | `requirements/specification.md` | Ready. User testing pending where applicable |
| To-be journey sketch | `design/interaction.md` | Ready. User testing pending where applicable |
| User flows first with decisions, errors and exits | `design/interaction.md` | Ready. User testing pending where applicable |
| STN covering system and user events, feedback, confirmation, error, cancel, undo and timeout | `design/interaction.md`, then corresponding app transitions | Ready. User testing pending where applicable |
| Low-fi wireframes for STN states and review with users | `design/wireframes.md` and genuine review notes | Wireframes ready. User review unmet |
| High-fi clickable prototype following heuristics and WCAG | [Local clickable prototype](http://localhost:8765/?prototype=1) and technical accessibility checks | Ready. User testing pending where applicable |
| Architecture diagram and stack rationale including UI, model, camera, data | `design/architecture.md` | Ready. User testing pending where applicable |
| Git, short sprints and working increments every two weeks | Git history and `report/jira-evidence.md` | Versioned implementation and audits. No fortnightly demo evidence |
| Choose PSL and agree on 30–50 signs with Deaf community members | Verified vocabulary in `data/selected-classes.csv` and genuine community agreement evidence | PSL selected. 40 labels verified. Community agreement unmet |
| Use an existing dataset or collect with informed consent | `data/feasibility.md` and archive audit | Verified both published archives |
| Extract hand and body landmarks with MediaPipe and train a classifier | Landmark contract, live extractor, training evidence | Hand extraction and model verified. Body landmarks unmet and real signer run pending |
| Real-time scoped text recognition, confidence and optional speech | Camera preview/capture, visible prediction/uncertainty, user-triggered speech | Replay and emulated stream verified. Real signer and audible speech checks pending |
| Correction and feedback | User-visible accept, retry and correction, technical checks | Implemented and technically checked |
| One story and test for each Project 10 use case | Clinic, bank, school, directions and practice scenarios in `requirements/specification.md` and `evaluation/test-plan.md` | Stories and test cases documented. Participant execution pending |
| Evaluate model accuracy and usability with Deaf and hearing participants | `evaluation/model-results.md` and distinct participant evidence | Model evaluation done. Participant evaluation unmet |
| 10–15 representative users, realistic tasks, success, time, errors, SUS and open-ended interview | `evaluation/test-plan.md`, consented participant results | Plan and response templates ready. Participant results unmet |
| Fix top problems and retest | `evaluation/technical-checks.md` and participant retest if conducted | Technical fixes and retest recorded. Participant retest unmet |
| Design rationale with empathy maps, personas, journeys, tasks, flows and STN appendices | `report/final-report.md` and linked artifacts | Ready. User testing pending where applicable |
| Cite design/tool references or inspirations and submit prompts actually used | `report/prompts/`, `report/final-report.md` | Project brief copied. Record additional prompts when used |
| Working system and graceful error handling | `app/`, `model/`, launch instructions and `evaluation/technical-checks.md` | Working local app and replay verified. Physical webcam with a signer pending |
| User manual and short demonstration video | `report/user-manual.md` and `demo/recording-plan.md` or genuine recording | Manual and exact recording plan ready. Recording pending |
| Final report, presentation, organized hand-in | `report/final-report.md`, `presentation/`, `README.md` | Ready. User testing pending where applicable |
| Marking criteria: research quality, usability, technical completeness, evaluation quality, documentation | Research evidence and gaps, interface and check results, model/app, evaluation package and report respectively | In progress |

See [evidence ready for existing Jira items](../report/jira-evidence.md) and [developer test results](../evaluation/technical-checks.md). A signed webcam demo and participant data remain open.
