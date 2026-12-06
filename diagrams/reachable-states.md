# Reachable states checked by TLC

The lesson diagrams show the controller modes. These expanded graphs show each reachable combination of mode and occupancy in the fixed models. Every labeled arrow comes from TLC. TLA+ stuttering leaves all variables unchanged and is omitted from the drawings.

## 1. One-way streets

[Return to the lab](../lessons/01-one-way.md)

```mermaid
stateDiagram-v2
  s0: All red
  s1: East green
  s2: South green
  [*] --> s0
  s0 --> s1: GrantEast
  s0 --> s2: GrantSouth
  s1 --> s0: Clear
  s2 --> s0: Clear
```

## 2. Mixed street directions

[Return to the lab](../lessons/02-mixed.md)

```mermaid
stateDiagram-v2
  s0: East and West green / inside empty
  s1: East and West green / inside East
  s2: East and West green / inside West
  s3: All red after East and West / inside empty
  s4: East and West green / inside East + West
  s5: South green / inside empty
  s6: All red after East and West / inside East
  s7: All red after East and West / inside West
  s8: South green / inside South
  s9: All red after East and West / inside East + West
  s10: All red after South / inside empty
  s11: All red after South / inside South
  [*] --> s0
  s0 --> s1: Enter
  s0 --> s2: Enter
  s0 --> s3: Close
  s1 --> s0: Leave
  s1 --> s4: Enter
  s1 --> s6: Close
  s2 --> s0: Leave
  s2 --> s4: Enter
  s2 --> s7: Close
  s3 --> s5: Advance
  s4 --> s1: Leave
  s4 --> s2: Leave
  s4 --> s9: Close
  s5 --> s8: Enter
  s5 --> s10: Close
  s6 --> s3: Leave
  s7 --> s3: Leave
  s8 --> s5: Leave
  s8 --> s11: Close
  s9 --> s6: Leave
  s9 --> s7: Leave
  s10 --> s0: Advance
  s11 --> s10: Leave
```

## 3. Two-way streets and a protected turn

[Return to the lab](../lessons/03-two-way.md)

```mermaid
stateDiagram-v2
  s0: East and West green / inside empty
  s1: East and West green / inside East
  s2: East and West green / inside West
  s3: All red after East and West / inside empty
  s4: East and West green / inside East + West
  s5: North and South green / inside empty
  s6: All red after East and West / inside East
  s7: All red after East and West / inside West
  s8: North and South green / inside North
  s9: North and South green / inside South
  s10: All red after East and West / inside East + West
  s11: All red after North and South / inside empty
  s12: North and South green / inside North + South
  s13: Protected left green / inside empty
  s14: All red after North and South / inside North
  s15: All red after North and South / inside South
  s16: Protected left green / inside Left
  s17: All red after North and South / inside North + South
  s18: All red after Protected left / inside empty
  s19: All red after Protected left / inside Left
  [*] --> s0
  s0 --> s1: Enter
  s0 --> s2: Enter
  s0 --> s3: Close
  s1 --> s0: Leave
  s1 --> s4: Enter
  s1 --> s6: Close
  s2 --> s0: Leave
  s2 --> s4: Enter
  s2 --> s7: Close
  s3 --> s5: Advance
  s4 --> s1: Leave
  s4 --> s2: Leave
  s4 --> s10: Close
  s5 --> s8: Enter
  s5 --> s9: Enter
  s5 --> s11: Close
  s6 --> s3: Leave
  s7 --> s3: Leave
  s8 --> s5: Leave
  s8 --> s12: Enter
  s8 --> s14: Close
  s9 --> s5: Leave
  s9 --> s12: Enter
  s9 --> s15: Close
  s10 --> s6: Leave
  s10 --> s7: Leave
  s11 --> s13: Advance
  s12 --> s8: Leave
  s12 --> s9: Leave
  s12 --> s17: Close
  s13 --> s16: Enter
  s13 --> s18: Close
  s14 --> s11: Leave
  s15 --> s11: Leave
  s16 --> s13: Leave
  s16 --> s19: Close
  s17 --> s14: Leave
  s17 --> s15: Leave
  s18 --> s0: Advance
  s19 --> s18: Leave
```
