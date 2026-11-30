# How to read the diagrams

An architecture diagram is a map of how a system fits together. Each **box** is a part: a person, a program, a store of information or an outside service. Each **arrow** is something passing between two parts, such as a request or a message, and it points the way the information travels.

To read one:

1. **Find where the action starts.** It is usually a person or a trigger, often at the top left.
2. **Follow the arrows in order.** Numbers on the labels, where present, give the sequence.
3. **At each box, ask two questions.** What does this part do? What happens if it fails?
4. **Look for the gates.** Purple boxes are security or control steps, such as a sign-in check or a human approval. They are where the design stops bad outcomes.

## Colour key

| Colour | Kind of part |
|---|---|
| Blue | Person or device |
| Teal | Application or service |
| Amber | Stored data |
| Purple | Security or control step |
| Grey | Outside provider |

A dashed arrow means a supporting or optional connection rather than the main flow.

## Editing a diagram

Each diagram is drawn from a small source file in `diagrams/src`. Edit that file, never the picture, then run `python3 tools/build_diagrams.py build` followed by `python3 tools/build_diagrams.py check`. The look comes from `diagrams/theme.json`; delete that file to draw the plain white version. The build needs Python 3 and Google Chrome (it renders in the background without opening a window), and the check also needs the Pillow library.
