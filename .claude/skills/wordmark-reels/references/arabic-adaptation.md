# Arabic adaptation

The reference tricks were built for Latin script. Arabic differs in four ways that matter:

| Arabic fact | What it does to the tricks |
|---|---|
| **Letters join**, and each letter has up to 4 forms (isolated, initial, medial, final) | T1 (replace one letter) is risky: the replacement must keep the joining stroke on both sides, or the word falls apart. The safest letters to replace are the **non-joining** ones (ا د ذ ر ز و). They break the word naturally, so an object can sit after them. |
| **Dots tell letters apart** (ب ت ث ن ي, ج ح خ, ف ق, س ش, ص ض, ط ظ, ع غ, ر ز, د ذ) | Dots are the Arabic version of the i-dot: the best place to put an object (T2, T8). **But** a dot turned into an object must stay in the same place, and there must be the same number of them. Otherwise ب reads as ت or ن, and the word changes. Always check what the word becomes if the dot is misread. |
| **Long horizontal strokes (kashida/tatweel)** can stretch anywhere a letter joins | T7 (stroke becomes a line) is *stronger* in Arabic than in Latin: road, rope, wave, horizon or bridge. |
| **Tall strokes (ا ل ك ط)** | Work like Latin l/i/t: masts, trunks, poles, towers (T1, T10). |

## Where the tricks land in Arabic

- **T2 dot → head/object:** ن (one dot above a bowl), ب (one dot below), ت/ق (two dots, which can be eyes), ث/ش (three dots, which can be three of something).
- **T3 counter:** the closed shapes in ه ة م ف ق و ص ط. ة and ه are especially round, good for a cup, a face or a planet.
- **T7 stroke:** stretch the kashida (e.g. سـمـاء), or the long tails of ي ن ل ق at the end of a word, which are bowls under the line.
- **T6 letters act:** the same as Latin. Letters fall, hang, break or bounce. Joins make "broken" (مكسور) hit harder, because cutting a join is visible.

## Seed concepts (untested — judge each one with the test in SKILL.md before using it)

| Word | Idea | Trick | Risk |
|---|---|---|---|
| **قهوة** (coffee) | the round ة → a cup, and its 2 dots → steam rising | T3+T2 | Steam dots must stay as 2 dots above, or ة reads as ه |
| **نخلة** (palm) | ل → the trunk, with fronds at the top. The 2 dots of ة → dates | T10+T2 | Fronds could look like the hamza or other marks; keep them clearly above the letters |
| **قط** (cat) | the 2 dots of ق → cat eyes, the bowl of ق → face, ط's tall stroke → tail | T2+T3 | Strong. Check the face doesn't make ق read as ف |
| **نار** (fire) | the dot of ن → a flame | T2 | Easy and clean. Possibly too easy, so try to add a twist |
| **مكسور** (broken) | cut the join after ك, and drop the second half rotated, like "broken" | T6 | Already close to the reference *broken*. Admit that, or find another verb |
| **بحر** (sea) | stretch ب's long baseline into a wave line, and its dot below → a fish or a drop | T7+T2 | The drop must stay below the letter (ب) |
| **طيارة** (plane) | ط's tall stroke → tail fin, ي's 2 dots → windows | T1+T2 | Busy. Probably pick just one of the two |
| **صقر** (falcon, UAE) | ص loop → falcon head and beak, ق dots → eye(s) | T3+T2 | Needs a skilled drawing hand. Falcon icons are everywhere in the UAE, so it must look different |
| **ملعب** (stadium) | the dot of ب → a ball, with a dashed arc from ل | T2+T12 | Fine. Make sure the dot stays below |
| **هلال** (crescent) | ه's round shape → crescent moon (cut the inner circle off-centre) | T5 | Strong cultural meaning. Ramadan timing is ideal |
| **سلم** (ladder/peace — word play) | the teeth of س → ladder rungs, ل → the rail | T1 | Two meanings (سُلَّم ladder / سِلْم peace) is a good caption hook |

## Bilingual rule

If one brand needs both scripts, the idea should work in **both** with the *same object*.
For example, the same cup in coffee/قهوة: the o in English, the ة in Arabic. A matching pair like that is the strongest content for this channel (see `reel-format.md`, format B).

## Mockup results (v1, 2026-12-02, Cairo ExtraBold) — `mockups/arabic-mockups-v1.png`

| Concept | Verdict | Why |
|---|---|---|
| قهوة: ة dots → 2 coffee beans | **Pass, the strongest** | Same count and same place as the dots, so ة still reads. At 32px the beans just look like dots. One edit. Brown accent. |
| قط: ق dots → 2 cat eyes | **Pass** | Reads as a cat peeking over a wall (the ق body). One edit. Could be a cliché, but it works. |
| قط: eyes + ط upright → tail | Weak | Two edits, and the curled upright reads more like a cane or a hook than a tail. |
| هلال: ه loop → crescent (black) | Pass, but subtle | Still reads هلال. The crescent lies tips-down, so many viewers won't notice it without the reveal. Best as a video punchline. |
| هلال: same crescent in gold | Risky | At small size the gold drops out and the word starts to read **حلال**. |
| هلال: loop removed | **Fail** | It reads **حلال** ("halal"), a different word. |

**Rule learned:** the inner loop of initial ه is what tells it apart from ح. Reshape it, recolour it, but never remove it.
Before trusting an idea, check every edit at 90px or smaller, the size people see while scrolling.
