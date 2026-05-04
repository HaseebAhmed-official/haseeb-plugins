# Bloom's Taxonomy Question Patterns — CS/IT

Templates for generating practice questions at each Bloom's level, organized by common CS601 topics.
Used by the **exam-prep** skill to build adaptive question banks from lecture materials.

---

## Level 1 — Remember (Recall facts and definitions)

**Stems:**
- What is...?
- Define...
- List the...
- Name the...
- Which layer is responsible for...?
- How many layers does the ___ model have?

**CS/IT examples by topic:**

**Network Topologies:**
- What is mesh topology?
- List four types of network topologies.
- How many cables does a full mesh of n devices require?

**Protocol Models:**
- Name the five layers of the TCP/IP protocol suite.
- What does PDU stand for?
- Which layer of the OSI model handles encryption?

**Data Communication Basics:**
- Define bandwidth.
- What is the unit of frequency?
- What does SNR stand for?

**Signals:**
- What is the relationship between period and frequency?
- Define wavelength.
- What is a composite signal?

---

## Level 2 — Understand (Explain in own words)

**Stems:**
- Explain why...
- Describe the difference between...
- In your own words, what does ___ mean?
- Why is ___ important?
- How does ___ work?
- Compare ___ and ___.

**CS/IT examples by topic:**

**Network Topologies:**
- Explain why mesh topology is more reliable than star topology.
- Describe the difference between a hub and a switch.
- In your own words, explain why a switch only sends data to the destination port.

**Protocol Models:**
- Explain the difference between the OSI model and the TCP/IP model.
- Why does the TCP/IP model combine some OSI layers?
- Describe what happens at the Transport layer.

**Data Communication Basics:**
- Explain the difference between Nyquist bit rate and Shannon capacity.
- Why can't a real channel achieve the Nyquist bit rate?
- Describe how noise affects channel capacity.

**Signals:**
- Explain the difference between analog and digital signals.
- Why is bandwidth measured in Hz for analog signals but bps for digital?
- Describe how a composite signal is made up of simple signals.

---

## Level 3 — Apply (Use formulas and procedures)

**Stems:**
- Calculate...
- Given ___, find...
- Apply the formula to...
- How many ___ are needed for...?
- What is the ___ if...?
- Use ___ to determine...

**CS/IT examples by topic:**

**Network Topologies:**
- A network has 20 devices in full mesh. How many cables are needed?
- Each device in a mesh network of 12 devices needs how many I/O ports?
- A star network has 8 devices. How many cables are required?

**Data Rate / Capacity:**
- Calculate the Shannon capacity for a channel with B = 4 MHz and SNR = 31.
- A noiseless channel has bandwidth 3000 Hz and uses 8 signal levels. What is the maximum bit rate?
- Convert an SNR of 1000 to decibels.
- A channel has SNR_dB = 30 and bandwidth 2 MHz. Find the channel capacity.

**Signals:**
- A signal has frequency 500 MHz. Calculate its wavelength.
- A periodic signal has a period of 0.5 ms. What is its frequency?
- A composite signal contains frequencies from 2000 Hz to 5000 Hz. What is its bandwidth?

**Transmission:**
- How long does it take to transmit 2 MB of data over a 10 Mbps link?
- A file of 500 KB is sent over a 1 Gbps connection. Calculate the transmission time.

---

## Level 4 — Analyze (Break down and compare)

**Stems:**
- Compare ___ and ___ for this scenario...
- Why does ___ happen in this situation?
- Break down the process of...
- What would happen if...?
- Analyze the trade-offs between...
- Which factors affect...?

**CS/IT examples by topic:**

**Network Topologies:**
- Compare star and mesh topologies for a hospital network with 15 departments. Consider cost, reliability, and maintenance.
- A bus topology network starts experiencing more collisions as devices are added. Analyze why.
- What are the trade-offs between ring and star topologies for a small office?

**Protocol Models:**
- Why does the OSI model have 7 layers but TCP/IP has 5? What was the design rationale?
- Trace a web request through all 5 TCP/IP layers. What happens at each layer?
- Compare TCP and UDP for video streaming. Which factors matter most?

**Data Rate / Capacity:**
- A channel has both Nyquist and Shannon limits calculated. One gives 20 Kbps and the other gives 15 Kbps. Which one is the actual maximum? Why?
- How does increasing signal levels affect the Nyquist bit rate? What practical limit exists?
- Why might a channel's actual throughput be much lower than Shannon capacity?

---

## Level 5 — Evaluate (Judge and justify)

**Stems:**
- Which ___ would you recommend? Justify your choice.
- Is ___ a good solution for...? Why or why not?
- Evaluate the effectiveness of...
- What are the strengths and weaknesses of...?
- Do you agree that...? Defend your position.
- Which approach is more appropriate and why?

**CS/IT examples by topic:**

**Network Topologies:**
- A company has 50 computers across 3 floors. Which topology would you recommend? Justify your choice considering cost, scalability, and fault tolerance.
- A client insists on mesh topology for a 100-device network. Evaluate whether this is practical.
- Is a hybrid topology always better than a pure topology? Defend your answer.

**Protocol Models:**
- Is the OSI model still relevant today given that TCP/IP is the standard? Justify.
- A developer argues that the Application layer should handle encryption. Evaluate this claim using the OSI model.

**Data Rate / Capacity:**
- Is Nyquist or Shannon more useful for a network engineer? Why?
- A vendor claims their cable achieves 95% of Shannon capacity. Is this claim credible? Why or why not?

---

## Level 6 — Create (Design and synthesize)

**Stems:**
- Design a...
- Propose a solution for...
- Create a plan to...
- How would you build...?
- Develop a ___ that addresses...
- Combine ___ and ___ to solve...

**CS/IT examples by topic:**

**Network Topologies:**
- Design a network topology for a 3-building campus. Each building has 2 floors with 20 computers per floor. Specify the topology for each level and justify your choices.
- A hospital needs a network that can tolerate up to 2 simultaneous link failures without any department losing connectivity. Propose a design.

**Protocol Models:**
- Propose a simplified protocol stack for a sensor network that only needs to send temperature readings. Which layers would you keep, combine, or remove?
- Design a protocol for reliable file transfer between two computers. Specify what each layer of your design handles.

**Data Rate / Capacity:**
- A town needs internet connectivity for 500 homes. Given available bandwidth and noise conditions, design a system that maximizes aggregate throughput. Show all calculations.
- Create a comparison chart that helps a network administrator choose between different cable types based on bandwidth, distance, cost, and noise immunity.

---

## Question Quality Checklist

Before presenting any question, verify:

- [ ] Answerable from lecture materials alone (not requiring external knowledge)
- [ ] Clear, unambiguous wording with one correct answer
- [ ] Numerical questions verified programmatically (use math_verifier.py)
- [ ] Uses terminology consistent with the lectures
- [ ] MCQ distractors are plausible (based on common misconceptions)
- [ ] Appropriate difficulty for the Bloom's level
- [ ] Includes enough context for the student to attempt it
