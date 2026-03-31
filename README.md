# unknownapp
This is an unknown application written in Java. The program is a Library Management System. It allows users to manage a collection of items through a text-based menu.

---- For Submission (you must fill in the information below) ----
### Use Case Diagram
```mermaid
graph TD
    User((User)) --> UC1(Add New Item)
    User --> UC2(View All Items)
    User --> UC3(Remove Item)
    User --> UC4(Search Item)
    User --> UC5(Exit Program)
```

### Flowchart of the main workflow
```mermaid
graph TD
    Start([Start]) --> Menu[Display Main Menu]
    Menu --> Input{Select Option 1-5}
    
    Input -- 1 --> Add[Enter Details & Add Item]
    Add --> Menu
    
    Input -- 2 --> View[Display Item List]
    View --> Menu
    
    Input -- 3 --> Search[Search by ID/Name]
    Search --> Menu
    
    Input -- 4 --> Remove[Delete Item]
    Remove --> Menu
    
    Input -- 5 --> Stop([Exit Program])
```
### Prompts
1. "Analyze the Java program structure from GitHub cragkhit/unknownapp and identify the core functionality."
2. "Generate a Python script that replicates the logic of adding and listing objects from a Java ArrayList implementation."
3. "Create a Mermaid flowchart for a CLI-based menu system with 5 options."
