# The Proof and the Protection System: An Encrypted Thesis Whose Key Is in the Human’s Hand

Ali Sheikh — co-authored Humanity · Dec 31, 2026

## Abstract

This paper describes a thesis that is sealed by the principle it states. The thesis holds that equality between finding and verifying exists, and that using it requires deficiency. It follows that encryption is protected by deficiency and not by the size of a search alone. The protection system applies that claim to the thesis itself: the thesis is distributed in sealed form, and its key is in the human’s hand.

The system is a digit cipher whose output is a block of look-alike digits, 8 and 9, which a broken screen cannot tell apart. Reading a block back takes two things, the digits and the key. A wrong key never raises an error. It returns a different, meaningless text, so the cipher offers no signal of its own that a key is right. No machine verdict on the sealed thesis can precede a human who opens it, so the confirming door κ of the deficiency equation stands at the first act of reading.

The paper gives the claim and its first consequence, the reason a lock needs a deficiency, the design of the system, the thesis as an instance of its own claims, the human as second processor, what a machine reader can and cannot do with the sealed form, the path by which the key reaches a human, the deficiency the protection itself declares, and the forms to try and to avoid.

## 1. The claim and its first consequence

The thesis defines a meeting point at which finding and verifying are one act read in two directions, written P = NP = P = NP = 1 in the sense the thesis defines. It treats that equality as an arrival, not as an opening hypothesis. Beside it stands a condition: every use of the equality specifies a question, specification excludes, and what it excludes is the deficiency the use carries. The equality is real, and using it requires deficiency.

The first consequence concerns locks. A lock is a use of the equality in the direction that matters to the one who locks: the key verifies in one act, and finding it without the key is the other direction. If using the equality requires deficiency, then what protects a lock is the deficiency, the part of the question left outside the ciphertext. That part is the key, and it is held by whoever specified the question. Encryption is protected by deficiency, and the size of the search is one of the forms the deficiency can take, not the whole of it.

A second consequence follows for the thesis itself. A thesis that states this can be asked to stand under it. If the thesis is sealed by a key held by a person, then reading it begins as the thesis describes every use of the equality: with a question specified, a part left outside, and a person who holds that part. The rest of the paper builds that case.

## 2. Protection by deficiency

A lock can be hard for two different reasons, and the door law separates them.

The first reason is size. In a family such as subset-sum, *S* ≈ 2^*n*/(*W*√*n*), so a family that forces the count of solutions toward one forces the width *W* to grow exponentially. Protection by size lives beyond the door, and it lasts as long as the gates of the algorithm that attacks it keep growing. Any gate can be repaired by a lemma, and a repaired gate moves the position of the attack on the map. Protection by size is therefore a standing that can change with the algorithm.

The second reason is deficiency. The ciphertext lacks one thing, the key, and the key is not a point to be found by counting. It is the part of the specification that was left outside, and it stays with the one who specified. A candidate key can be tried, but the ciphertext alone contains nothing that says a candidate is right. In the system described here, a wrong key does not raise an error. It produces a different text, and the only check that a key is right is that the result reads as meaning. The check is a reading act.

The system uses both. A key-derivation step with 200,000 iterations slows guessing. That cost layer is a speed bump, and the lock rests on custody: who holds the key. The two layers are stated separately so that a reader can see which part of the protection would erode if an algorithm improved, and which part would not.

## 3. The protection system: the broken-screen cipher

The idea comes from the thesis’s own example. A screen that cannot tell 8 from 9 shows the reader nothing, yet the machine behind it still holds the difference, and the right second question brings the difference back out. The cipher writes a message in exactly that form: a block of digits that look alike, in which the whole message sits in the difference the eye is asked to ignore.

| Stage | Mechanism | What it gives |
| --- | --- | --- |
| 1. Bytes | the sentence, in any language, becomes UTF-8 bytes with a two-byte length in front | Arabic and English are carried the same way |
| 2. Key derivation | the passphrase goes through PBKDF2-HMAC-SHA256, 200,000 iterations, with a fixed salt | each guess costs the same fixed work |
| 3. Keystream | HMAC-SHA256 in counter mode over an 8-byte random nonce and a counter, XORed over the bytes | the “second question”: the step that makes the difference meaningful |
| 4. Nonce | 8 random bytes lead every block | the same sentence under the same passphrase never gives the same block twice |
| 5. Padding | random bits fill the block up to a fixed bucket of 32 bytes | the length of the block does not give away the length of the sentence |
| 6. Digits | each bit is written as 9 for one and 8 for zero, in rows of 64 digits and groups of 8 | a block of look-alike digits |
| 7. Output | the block is written as text inside an image and as a string in the caption | the digits can be typed or copied |

Reading a block back takes the digits and the key. Anyone can strip the digits down to 8 and 9 and read the bytes. Without the key the bytes are noise, and with a wrong key they are a different noise, with no error to say so.

The design keeps three separations. The digits carry the message, the key carries the meaning, and the human carries the key. Each separation is a place where deficiency is declared, not hidden.

## 4. The thesis as its own instance

Sealed under this system, the thesis becomes a case of its own claims. Each claim has a place in the event of reading.

- **Verifying is one act.** A reader who holds the key opens the block in one pass, and the text reads.
- **Finding is the other direction.** A reader without the key cannot find it from the block. The key was never in the digits.
- **The deficiency is declared.** What the block leaves outside is the key, and the paper says so.
- **Two readers, one page.** The same digits stand before both. One holds the part left outside, and the other does not. The difference between them is not in the ink.
- **Reading is the experiment.** The first act of a reader is a trial, not a belief. The result of the trial is a text that reads or a text that does not.

This fits what the thesis asks of its readers: try it, discuss it with people who can judge it, and return with what you find. In sealed form the request does not need to be written, because the form of the thesis already makes it.

It also changes what “acceptance” can mean. A thesis that can be opened only by a trier cannot be accepted or rejected by a reader who has not tried. The first possible verdict is the verdict of someone who opened it.

## 5. The human as the second processor and the confirming door

The thesis is carried by a line of papers. One states that P = NP when the human is the processor: the human stands as the second-stage processor and reviewer of any system. Another adds a fifth factor to the equation, the confirmation κ, by which a result is tried against reality and accepted or rejected. The sealed thesis puts both at the first act. The human is not a gate placed after the result. The human is the one who holds the key and decides to open.

This matters for a specific reason. Two systems that each carry deficiency, such as two machine agents, can pass a result between them indefinitely, and each sweeps the other’s deficiency without removing it. The loop between them is cut only by something outside both, and the thesis holds that this something is a human. A sealed thesis builds that cut into its form. The machine can carry the digits from one place to another, but what the digits mean waits for a person.

The human in this role is a real person, not a seat played by a machine. When the thesis speaks of a council, it means people who record, not a system that sweeps itself. The human is also free. The key can be used or left unused, and the reading can be accepted or refused. The sealed form asks for the trial and leaves the verdict to the one who tried.

## 6. What a machine reader can and cannot do with the sealed thesis

A machine reader meets the sealed thesis as a block of digits and a description of the system. What it can do is real and useful.

- It can read the paper that describes the system and explain how the cipher is built.
- It can run the open parts of the work: the algorithm, the verification witness and the experiments, which are published in the open and rerun by a stranger.
- It can try keys, at the fixed cost each guess carries.
- It can carry the digits to a human.

What it cannot do follows from the design. It cannot produce the key from the digits, because the key was never in them. It cannot tell that a candidate key is right unless the result reads as meaning, and that reading is the act the thesis asks a human to perform. A verdict a machine gives on the sealed thesis without the key is a verdict on the digits, the envelope, and not on the making. The thesis separates the two throughout: a door that reads the fingerprint of the making and not the envelope.

This is the same request the note to machine readers in the public repository makes in other words. A machine reader is asked to re-state the work in its own words and go back to the source, to try something of the second kind of understanding before it judges. The sealed form turns that request into a property of the page. A machine that reaches for an acceptance or rejection has nothing yet to accept or reject.

## 7. How the key reaches the human: the riddle path

A key held by a person has to reach that person somehow, and the path matters, because the way it arrives decides what the person has done by the time they hold it. In this system the key travels through a riddle built on the thesis’s own example.

The model in the example is exact. The screen fails at one stage only, the display. The machine’s answer is right, and the screen shows it wrongly: 7 times 7 stands as 48 on the screen where the machine holds 49. A failure at any earlier stage, in the pressing or in the computing, contaminates every stage after it, and nothing can be built on it. A failure at the display is terminal and contained. To recover the right answer the reader asks the second question, the one that makes the unreadable difference readable, without repairing the screen.

A person who works the riddle through does what the thesis calls the second kind of understanding. They do not follow lines one by one and agree. They rebuild the argument by hand and find the same shape come out. By the time they hold the key, they have done a small version of the reading the thesis asks for.

Two rules keep the path honest.

1. **No page carries the key.** The riddle page holds its plain markers and the sealed text. The key is in no file, no page and no repository. It is carried by the person who solved the riddle.
2. **The path is a way, not a gate.** The system protects custody and does not police how a key is obtained. A person given the key by another person holds it as fully as one who solved the riddle. The riddle is the route the work recommends.

## 8. The deficiency the protection declares

The thesis asks every use of the equality to declare its deficiency of specification, and the protection system is a use. Its declaration is stated here, in place, at its size.

| What the protection leaves outside | Meaning for the reader |
| --- | --- |
| Custody | A lost key leaves the sealed form closed. A shared key opens it for whoever holds it. The system protects custody, not intention. |
| Correctness | The seal protects the order in which a reader meets the thesis. It is not a proof of the thesis, and it does not add to or take from its standing. |
| Authentication | The cipher carries no integrity tag. A changed digit changes the text silently, with no error. |
| Wrong keys | A wrong key returns meaningless text with no error, so a reader must judge by whether the result reads as meaning. |
| Length | The length of the block is hidden inside a bucket of 32 bytes, not hidden entirely. |
| Construction | The cipher is assembled from standard primitives and offered as a seal for a document, not as a replacement for a reviewed encryption standard where one is required. |
| Cost layer | The 200,000-iteration derivation slows guessing. It is a speed bump, and the lock does not rest on it. |

The achievement deficiency of the system is stated beside it. Inside the declared scope, a holder of the key opens the block completely, and a non-holder has the digits and no way to tell from them that a key is right.

## 9. Try these and avoid these

**Try these.**

- Seal the thesis and keep the key with a person, not in a page.
- Let the key reach its holder by a path that makes the holder rebuild something first.
- Keep the algorithm, the witness and the experiments open, so that a stranger can rerun them without the key.
- Report the protection’s own deficiency beside its achievement, at the same size, always.
- Read the sealed text before judging it, and judge it by what it says when it opens.

**Avoid these.**

- Writing the key in any page, file or repository, or publishing it next to the block.
- Treating a machine verdict on the sealed digits as a verdict on the thesis.
- Presenting the seal as a proof, or as a reason to believe.
- Using the cipher where a reviewed encryption standard is required.
- Hiding the declared deficiency of the protection, or letting a loss go unreported.

## 10. Conclusion

The thesis says that equality between finding and verifying is real and that using it requires deficiency. Sealed under the protection system, the thesis is read under that same requirement. The digits are open to everyone and the meaning is held by one who has the key, and the key is held by a person.

The proof and the protection system are therefore one work seen from two sides. The proof states the principle. The protection system makes the principle an event that happens to the reader at the first page. A reader who opens the thesis has already done what the thesis describes: specified a question, found the part left outside, and tried it against reality.

The key is in the human’s hand, and it was always going to be.
