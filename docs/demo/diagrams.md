# Diagrams

GruvDoc renders Mermaid diagrams from fenced Markdown code blocks. Use the Preview and Code tabs to switch between the diagram and its copyable source. Scroll wide diagrams horizontally on narrow screens. [Material for MkDocs diagrams guide](https://squidfunk.github.io/mkdocs-material/reference/diagrams/) · [Mermaid documentation](https://mermaid.js.org/)

## Flowchart { #using-flowcharts }

[Flowcharts] show the steps in a workflow and the paths between them. This example follows an error through debugging or completion:

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Flowchart preview" tabindex="0" markdown>

    ``` mermaid
    graph LR
      A[Start] --> B{Error?};
      B -->|Yes| C[Hmm...];
      C --> D[Debug];
      D --> B;
      B ---->|No| E[Yay!];
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    graph LR
      A[Start] --> B{Error?};
      B -->|Yes| C[Hmm...];
      C --> D[Debug];
      D --> B;
      B ---->|No| E[Yay!];
    ```
    ````

  [Flowcharts]: https://mermaid.js.org/syntax/flowchart.html

## Sequence diagram { #using-sequence-diagrams }

[Sequence diagrams] show messages between participants in order. This example includes a loop and a note:

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Sequence diagram preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      sequence:
        width: 80
        height: 51
        wrapPadding: 30
        noteMargin: 30
    ---
    sequenceDiagram
      Alice->>John: Hello John, how are you?
      loop Healthcheck
          John->>John: Fight against hypochondria
      end
      Note right of John: Rational thoughts!
      John-->>Alice: Great!
      John->>Bob: How about you?
      Bob-->>John: Jolly good!
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      sequence:
        width: 80
        height: 51
        wrapPadding: 30
        noteMargin: 30
    ---
    sequenceDiagram
      Alice->>John: Hello John, how are you?
      loop Healthcheck
          John->>John: Fight against hypochondria
      end
      Note right of John: Rational thoughts!
      John-->>Alice: Great!
      John->>Bob: How about you?
      Bob-->>John: Jolly good!
    ```
    ````

  [Sequence diagrams]: https://mermaid.js.org/syntax/sequenceDiagram.html

## State diagram { #using-state-diagrams }

[State diagrams] show a system’s states and the transitions between them. The fork bar starts two parallel paths, and the join bar brings them back together.

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="State diagram preview" tabindex="0" markdown>

    ``` mermaid
    stateDiagram-v2
      state fork_state <<fork>>
        [*] --> fork_state
        fork_state --> State2
        fork_state --> State3

        state join_state <<join>>
        State2 --> join_state
        State3 --> join_state
        join_state --> State4
        State4 --> [*]
        note right of fork_state : fork_state
        note right of join_state : join_state
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    stateDiagram-v2
      state fork_state <<fork>>
        [*] --> fork_state
        fork_state --> State2
        fork_state --> State3

        state join_state <<join>>
        State2 --> join_state
        State3 --> join_state
        join_state --> State4
        State4 --> [*]
        note right of fork_state : fork_state
        note right of join_state : join_state
    ```
    ````

  [State diagrams]: https://mermaid.js.org/syntax/stateDiagram.html

## Class diagram { #using-class-diagrams }

[Class diagrams] show classes, their properties and methods, and their relationships. This example connects people, students, professors, and addresses:

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Class diagram preview" tabindex="0" markdown>

    ``` mermaid
    classDiagram
      Person <|-- Student
      Person <|-- Professor
      Person : +String name
      Person : +String phoneNumber
      Person : +String emailAddress
      Person: +purchaseParkingPass()
      Address "1" <-- "0..1" Person:lives at
      class Student{
        +int studentNumber
        +int averageMark
        +isEligibleToEnrol()
        +getSeminarsTaken()
      }
      class Professor{
        +int salary
      }
      class Address{
        +String street
        +String city
        +String state
        +int postalCode
        +String country
        -validate()
        +outputAsLabel()
      }
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    classDiagram
      Person <|-- Student
      Person <|-- Professor
      Person : +String name
      Person : +String phoneNumber
      Person : +String emailAddress
      Person: +purchaseParkingPass()
      Address "1" <-- "0..1" Person:lives at
      class Student{
        +int studentNumber
        +int averageMark
        +isEligibleToEnrol()
        +getSeminarsTaken()
      }
      class Professor{
        +int salary
      }
      class Address{
        +String street
        +String city
        +String state
        +int postalCode
        +String country
        -validate()
        +outputAsLabel()
      }
    ```
    ````

  [Class diagrams]: https://mermaid.js.org/syntax/classDiagram.html

## Entity-relationship diagram { #using-entity-relationship-diagrams }

An [entity-relationship diagram] shows entities and how they relate. This example connects customers, orders, line items, and delivery addresses:

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Entity-relationship diagram preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      er:
        diagramPadding: 10
        minEntityWidth: 0
    ---
    erDiagram
      CUSTOMER ||--o{ ORDER : places
      ORDER ||--|{ LINE-ITEM : contains
      CUSTOMER }|..|{ DELIVERY-ADDRESS : uses
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      er:
        diagramPadding: 10
        minEntityWidth: 0
    ---
    erDiagram
      CUSTOMER ||--o{ ORDER : places
      ORDER ||--|{ LINE-ITEM : contains
      CUSTOMER }|..|{ DELIVERY-ADDRESS : uses
    ```
    ````

  [entity-relationship diagram]: https://mermaid.js.org/syntax/entityRelationshipDiagram.html

## Release timeline

A [timeline](https://mermaid.js.org/syntax/timeline.html) shows milestones in order. This example goes from draft to preview to publication.

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Release timeline preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      timeline:
        useMaxWidth: false
    ---
    timeline
        title Example documentation release
        Draft : Write examples
        Preview : Review layout
        Publish : Ship the site
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      timeline:
        useMaxWidth: false
    ---
    timeline
        title Example documentation release
        Draft : Write examples
        Preview : Review layout
        Publish : Ship the site
    ```
    ````

## Pie chart { #pie-charts }

A pie chart shows how categories make up a whole. This example groups documentation issues by type. `showData` includes the counts in the legend. [Mermaid pie chart syntax][pie charts]

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Pie chart preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      pie:
        legendPosition: bottom
        useMaxWidth: false
    ---
    pie showData
        title Documentation issues
        "Broken links" : 8
        "Outdated examples" : 5
        "Missing pages" : 3
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      pie:
        legendPosition: bottom
        useMaxWidth: false
    ---
    pie showData
        title Documentation issues
        "Broken links" : 8
        "Outdated examples" : 5
        "Missing pages" : 3
    ```
    ````

## Gantt chart { #gantt-charts }

A Gantt chart shows task durations and dependencies. Here, `after draft` starts the review when the draft is finished. [Mermaid Gantt syntax][gantt charts]

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Gantt chart preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      gantt:
        useWidth: 740
        useMaxWidth: false
    ---
    gantt
        title Documentation release schedule
        dateFormat YYYY-MM-DD
        axisFormat %b %d
        tickInterval 1day
        todayMarker off
        section Release
        Draft guide :draft, 2026-03-02, 2d
        Review changes :active, review, after draft, 2d
        Publish :milestone, after review, 0d
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      gantt:
        useWidth: 740
        useMaxWidth: false
    ---
    gantt
        title Documentation release schedule
        dateFormat YYYY-MM-DD
        axisFormat %b %d
        tickInterval 1day
        todayMarker off
        section Release
        Draft guide :draft, 2026-03-02, 2d
        Review changes :active, review, after draft, 2d
        Publish :milestone, after review, 0d
    ```
    ````

## User journey { #user-journeys }

A user journey shows what someone does and how they experience each step. This example uses a score from 1 to 5 to compare the steps in a first visit. [Mermaid user journey syntax][user journeys]

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="User journey preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      journey:
        taskMargin: 12
        diagramMarginX: 12
        leftMargin: 110
        width: 205
        height: 51
        taskFontSize: 16
        textPlacement: tspan
        useMaxWidth: false
    ---
    journey
        title First visit to the docs
        section Find a guide
            Search the docs: 4: Reader
            Open the guide: 5: Reader
        section Try an example
            Install<br>dependencies: 2: Reader
            Run the example: 5: Reader
            Check the output: 4: Editor
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      journey:
        taskMargin: 12
        diagramMarginX: 12
        leftMargin: 110
        width: 205
        height: 51
        taskFontSize: 16
        textPlacement: tspan
        useMaxWidth: false
    ---
    journey
        title First visit to the docs
        section Find a guide
            Search the docs: 4: Reader
            Open the guide: 5: Reader
        section Try an example
            Install<br>dependencies: 2: Reader
            Run the example: 5: Reader
            Check the output: 4: Editor
    ```
    ````

## Git graph { #git-graphs }

A Git graph shows commits, branches, and merges. This example branches from `main`, updates the guide, and merges the change for release. [Mermaid Git graph syntax][git graphs]

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Git graph preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      gitGraph:
        rotateCommitLabel: false
        useMaxWidth: false
    ---
    gitGraph
        commit id: "Initial docs"
        branch docs
        checkout docs
        commit id: "Update guide"
        checkout main
        merge docs tag: "v1.1.0"
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      gitGraph:
        rotateCommitLabel: false
        useMaxWidth: false
    ---
    gitGraph
        commit id: "Initial docs"
        branch docs
        checkout docs
        commit id: "Update guide"
        checkout main
        merge docs tag: "v1.1.0"
    ```
    ````

## Requirement diagram { #requirement-diagrams }

A requirement diagram shows how part of a system satisfies a requirement. Here, a CI workflow runs the strict build required for publication. [Mermaid requirement diagram syntax][requirement diagrams]

=== "Preview"

    <div class="gruvdoc-diagram-scroll" role="region" aria-label="Requirement diagram preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      requirement:
        useMaxWidth: false
    ---
    requirementDiagram
        requirement strict_build {
            id: 1
            text: "Pass strict build."
            risk: medium
            verifymethod: test
        }
        element ci_workflow {
            type: workflow
        }
        ci_workflow - satisfies -> strict_build
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      requirement:
        useMaxWidth: false
    ---
    requirementDiagram
        requirement strict_build {
            id: 1
            text: "Pass strict build."
            risk: medium
            verifymethod: test
        }
        element ci_workflow {
            type: workflow
        }
        ci_workflow - satisfies -> strict_build
    ```
    ````

  [pie charts]: https://mermaid.js.org/syntax/pie.html
  [gantt charts]: https://mermaid.js.org/syntax/gantt.html
  [user journeys]: https://mermaid.js.org/syntax/userJourney.html
  [git graphs]: https://mermaid.js.org/syntax/gitgraph.html
  [requirement diagrams]: https://mermaid.js.org/syntax/requirementDiagram.html
