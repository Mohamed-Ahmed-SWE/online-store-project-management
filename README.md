# Online Store Project Plan

A project management plan for building an online store. It schedules the work in ProjectLibre and finds the activities that decide the launch date.

This is a plan, not a working website. It was made for the Project Management course (HUM431) at Elsewedy University of Technology.

![Gantt chart in ProjectLibre](docs/images/gantt.jpg)

## Demo video





https://github.com/user-attachments/assets/c8825fe2-f06e-4041-9c1c-a9533feb41fc





[Download the video](docs/online-store-plan.mp4) (63 seconds, with voice and captions)

## Team

Mohamed Ahmed, Ziad Ashraf Abdelfattah, John Nabil, Hassan Ahmed Fouad, Ahmed Hossam Eldeen, Alley Eldin Tamer Reyad and Ahmed Moataz Abdallah Mohamed Kandil.

## Result

| Question | Answer |
|---|---|
| How long is the project? | 33 working days, 4 January to 17 February 2027 |
| Which path is critical? | A, C, E, F, I, J, K |
| How late can front-end work be? | 4 days in total |
| How late can content work be? | 10 days in total |

The database, back end and payment work need the closest follow-up. A delay in any of them moves the launch.

## Activities

ES, EF, LS and LF are the early and late start and finish, in working days from day 0. An activity with no slack is critical.

| ID | Activity | Days | After | ES | EF | LS | LF | Slack |
|---|---|---|---|---|---|---|---|---|
| **A** | Requirements Analysis | 4 | | 0 | 4 | 0 | 4 | **0** |
| B | UI/UX Design and Prototype | 5 | A | 4 | 9 | 8 | 13 | 4 |
| **C** | Database Design | 3 | A | 4 | 7 | 4 | 7 | **0** |
| D | Front-End Development | 10 | B | 9 | 19 | 13 | 23 | 4 |
| **E** | Back-End Development | 12 | C | 7 | 19 | 7 | 19 | **0** |
| **F** | Payment Gateway Integration | 4 | E | 19 | 23 | 19 | 23 | **0** |
| G | Product Data Collection | 5 | A | 4 | 9 | 14 | 19 | 10 |
| H | Product Content and Photos | 4 | G | 9 | 13 | 19 | 23 | 10 |
| **I** | System Integration | 3 | D, F, H | 23 | 26 | 23 | 26 | **0** |
| **J** | Testing and Bug Fixing | 5 | I | 26 | 31 | 26 | 31 | **0** |
| **K** | Deployment and Launch | 2 | J | 31 | 33 | 31 | 33 | **0** |

```mermaid
flowchart LR
    A[A Requirements] --> B[B UI/UX Design] --> D[D Front End] --> I[I Integration]
    A --> C[C Database] --> E[E Back End] --> F[F Payment] --> I
    A --> G[G Product Data] --> H[H Content] --> I
    I --> J[J Testing] --> K[K Launch]
    classDef critical fill:#fde2e0,stroke:#b3261e,color:#5c1410
    class A,C,E,F,I,J,K critical
```

## Files

| File | What it is |
|---|---|
| `project/Online_Store.pod` | The plan, opens in ProjectLibre |
| `project/Online_Store.xml` | The same activities for Microsoft Project or any tool that reads its XML |
| `project/Online_Store_Presentation.pptx` | The course presentation |
| `project/plan.py` | Calculates the critical path and writes the XML file |

To repeat the calculation, you need only Python 3:

```bash
cd project
python plan.py
```

## ProjectLibre screens

![Late start, late finish and slack](docs/images/table.jpg)

| Start of the network diagram | End of the network diagram |
|---|---|
| ![Network diagram, part 1](docs/images/network1.jpg) | ![Network diagram, part 2](docs/images/network2.jpg) |

## License

[MIT](LICENSE)

## Author

Mohamed Ahmed, Computer Science student. [GitHub](https://github.com/Mohamed-Ahmed-SWE)
