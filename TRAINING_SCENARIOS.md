# Ransomware Simulation Training Scenarios

## Educational Training Guide for Cybersecurity Professionals

---

**⚠️ All scenarios must be conducted in isolated, authorized environments only**

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [Beginner Scenarios](#beginner-scenarios)
3. [Intermediate Scenarios](#intermediate-scenarios)
4. [Advanced Scenarios](#advanced-scenarios)
5. [Red Team vs Blue Team Exercises](#red-team-vs-blue-team-exercises)
6. [Assessment and Certification](#assessment-and-certification)

---

## Getting Started

### Prerequisites

- [ ] Isolated virtual machine or container
- [ ] Educational ransomware simulator installed
- [ ] Network isolated from production
- [ ] Sandbox environment verified
- [ ] Authorization obtained
- [ ] Backup of VM snapshot

### Safety Checklist

Before starting any scenario:

1. ✅ Verify VM is isolated (no network bridges to production)
2. ✅ Create VM snapshot for quick recovery
3. ✅ Confirm sandbox markers are present
4. ✅ Review ethical guidelines
5. ✅ Document training session (who, what, when, why)

---

## Beginner Scenarios

### Scenario 1: Understanding File Encryption

**Duration**: 30 minutes
**Difficulty**: Beginner
**Learning Objectives**:
- Understand how ransomware encrypts files
- Recognize encrypted file indicators
- Learn basic cryptography concepts

**Steps**:

1. **Setup** (5 minutes):
   ```bash
   # Activate simulator
   python ransomware_simulator.py

   # Create sandbox marker
   touch .sandbox_marker
   ```

2. **Create Test Files** (5 minutes):
   - Select option 4 from menu
   - Create 10 sample files
   - Review sample file contents
   - Note original file extensions

3. **Run Encryption** (10 minutes):
   - Select option 1 (Run full encryption simulation)
   - Observe the encryption process
   - Review the generated ransom note
   - Examine encrypted file properties

4. **Analysis** (10 minutes):
   - Compare original vs encrypted file sizes
   - Attempt to open encrypted files
   - Review the encryption key file
   - Check behavioral logs

**Questions to Answer**:
1. What file extension do encrypted files have?
2. Can you read encrypted files with a text editor?
3. Where is the encryption key stored?
4. How many files were encrypted?

**Deliverable**: Write a brief report (1 page) explaining the encryption process you observed.

---

### Scenario 2: Ransom Note Analysis

**Duration**: 20 minutes
**Difficulty**: Beginner
**Learning Objectives**:
- Analyze ransom note content
- Identify psychological tactics
- Recognize social engineering elements

**Steps**:

1. **Generate Ransom Note** (5 minutes):
   - Run encryption simulation
   - Locate `RANSOM_NOTE.txt` in sandbox
   - Read the complete note

2. **Analysis** (15 minutes):
   - Identify key information in the note
   - List psychological pressure tactics
   - Note technical details provided
   - Compare with real ransomware notes

**Questions to Answer**:
1. What information does the note provide to victims?
2. What deadline or urgency tactics are used?
3. How does the note create fear or pressure?
4. What payment methods are mentioned?

**Deliverable**: Annotated ransom note with identified tactics highlighted.

---

### Scenario 3: File Recovery Process

**Duration**: 30 minutes
**Difficulty**: Beginner
**Learning Objectives**:
- Understand decryption process
- Learn importance of key management
- Practice recovery procedures

**Steps**:

1. **Pre-Recovery Assessment** (5 minutes):
   - Count encrypted files
   - Verify encryption key exists
   - Document current state

2. **Run Decryption** (10 minutes):
   - Select option 2 (Run decryption)
   - Observe decryption process
   - Monitor file restoration

3. **Verification** (10 minutes):
   - Count recovered files
   - Verify file contents
   - Check file integrity
   - Compare with originals

4. **Key Management Exercise** (5 minutes):
   - Try decryption WITHOUT key (delete key first)
   - Observe failure
   - Restore key and retry

**Questions to Answer**:
1. How many files were successfully decrypted?
2. What happens if the encryption key is lost?
3. How long did decryption take compared to encryption?
4. Were all files perfectly restored?

**Deliverable**: Recovery procedure documentation.

---

## Intermediate Scenarios

### Scenario 4: Behavioral Analysis and IOC Identification

**Duration**: 45 minutes
**Difficulty**: Intermediate
**Learning Objectives**:
- Identify ransomware behaviors
- Extract Indicators of Compromise (IOCs)
- Create detection signatures

**Steps**:

1. **Run Full Simulation with Monitoring** (15 minutes):
   - Start system monitoring (Task Manager, Resource Monitor)
   - Run encryption simulation
   - Observe:
     - CPU usage patterns
     - Disk I/O activity
     - File system changes
     - Process behavior

2. **Generate Analysis Reports** (10 minutes):
   - Select option 3 (Generate analysis reports)
   - Review `behavioral_analysis.json`
   - Examine `iocs.json`
   - Study generated YARA rule

3. **IOC Extraction** (15 minutes):
   - List file-based IOCs
   - Identify behavioral IOCs
   - Document process indicators
   - Note timing patterns

4. **Detection Rule Creation** (5 minutes):
   - Review generated YARA rule
   - Understand rule components
   - Identify how it detects the simulator

**Questions to Answer**:
1. What suspicious behaviors were logged?
2. How quickly did mass encryption occur?
3. What file patterns can be used for detection?
4. What process behaviors are suspicious?

**Deliverable**:
- IOC report with at least 10 indicators
- Custom detection rule or signature

---

### Scenario 5: Simulating Different Ransomware Families

**Duration**: 60 minutes
**Difficulty**: Intermediate
**Learning Objectives**:
- Compare ransomware families
- Understand variant differences
- Recognize family-specific TTPs

**Steps**:

1. **Research Phase** (15 minutes):
   - Review `RANSOMWARE_KNOWLEDGE_BASE.md`
   - Select 3 ransomware families (e.g., WannaCry, Ryuk, LockBit)
   - Note their unique characteristics

2. **Simulation Customization** (20 minutes):
   - Run baseline simulation
   - Document default behavior
   - Consider how to modify for different families
   - Note differences in:
     - File extensions
     - Ransom note styles
     - Encryption speed
     - Target file types

3. **Comparative Analysis** (20 minutes):
   - Create comparison matrix
   - List unique IOCs per family
   - Identify common patterns
   - Document detection strategies

4. **Report Generation** (5 minutes):
   - Document findings
   - Create family comparison chart

**Questions to Answer**:
1. What are 3 key differences between the families?
2. Which family is fastest at encryption?
3. What unique IOCs does each family have?
4. How would you detect each family?

**Deliverable**: Ransomware family comparison matrix.

---

### Scenario 6: Incident Response Simulation

**Duration**: 90 minutes
**Difficulty**: Intermediate
**Learning Objectives**:
- Practice incident response procedures
- Follow IR playbook
- Document incident timeline

**Steps**:

1. **Preparation** (10 minutes):
   - Review incident response plan
   - Assign IR roles (if team exercise)
   - Prepare documentation templates
   - Set up monitoring tools

2. **Detection Phase** (15 minutes):
   - "Discover" the ransomware (run simulation)
   - Document initial indicators
   - Determine scope
   - Classify incident severity

3. **Containment** (20 minutes):
   - Simulate network isolation
   - Identify affected systems
   - Preserve evidence:
     - Copy logs
     - Document file states
     - Save encryption key location
   - Stop encryption spread

4. **Eradication** (15 minutes):
   - Identify root cause
   - Document attack vector
   - Remove ransomware artifacts
   - Verify complete removal

5. **Recovery** (20 minutes):
   - Run decryption process
   - Verify file integrity
   - Restore normal operations
   - Document recovery steps

6. **Lessons Learned** (10 minutes):
   - What worked well?
   - What could be improved?
   - Update IR playbook
   - Document recommendations

**Questions to Answer**:
1. How long from detection to containment?
2. What evidence was preserved?
3. What was the attack vector?
4. What improvements are recommended?

**Deliverable**: Complete incident response report following standard IR format.

---

## Advanced Scenarios

### Scenario 7: Building Custom Detection Rules

**Duration**: 120 minutes
**Difficulty**: Advanced
**Learning Objectives**:
- Create YARA rules
- Develop SIEM correlation rules
- Build behavioral detection logic

**Steps**:

1. **YARA Rule Development** (40 minutes):
   - Analyze simulator binary/code
   - Identify unique strings
   - Create custom YARA rule
   - Test rule accuracy
   - Avoid false positives

   ```yara
   rule Custom_RansomSim_Detection
   {
       meta:
           description = "Your custom detection rule"
           author = "Your Name"
           date = "2025-01-15"

       strings:
           $string1 = "Your identified string"
           $string2 = "Another pattern"

       condition:
           all of them
   }
   ```

2. **SIEM Correlation Rule** (40 minutes):
   - Review behavioral logs
   - Identify event sequences
   - Create correlation logic
   - Example: Multiple file modifications + shadow copy deletion

   ```
   IF (mass_file_modification AND shadow_copy_deletion)
   WITHIN 60 seconds
   THEN ALERT "Potential Ransomware Activity"
   ```

3. **Testing and Validation** (30 minutes):
   - Run simulation
   - Verify rules trigger
   - Check for false positives
   - Tune detection thresholds

4. **Documentation** (10 minutes):
   - Document rule logic
   - Specify triggering conditions
   - Define recommended responses

**Deliverable**:
- At least 2 YARA rules
- At least 1 SIEM correlation rule
- Testing documentation

---

### Scenario 8: Red Team vs Blue Team Exercise

**Duration**: 3-4 hours
**Difficulty**: Advanced
**Learning Objectives**:
- Practice adversarial simulation
- Test detection capabilities
- Improve defensive posture

**Team Structure**:
- **Red Team** (1-2 people): Simulate attacker
- **Blue Team** (2-3 people): Defend and detect
- **White Cell** (1 person): Facilitate and judge

**Red Team Objectives**:
1. Run ransomware simulation without detection
2. Encrypt maximum files before detection
3. Exfiltrate "sensitive" data (simulated)
4. Establish persistence
5. Document Blue Team response time

**Blue Team Objectives**:
1. Detect simulation as quickly as possible
2. Contain the threat
3. Preserve evidence
4. Recover encrypted files
5. Identify attack vector
6. Document incident

**Exercise Flow**:

**Phase 1: Preparation** (30 minutes)
- Red Team: Plan attack approach
- Blue Team: Configure monitoring
- White Cell: Prepare scoring criteria

**Phase 2: Execution** (60-90 minutes)
- Red Team: Execute simulation
- Blue Team: Monitor and detect
- White Cell: Observe and time events

**Phase 3: Response** (60 minutes)
- Blue Team: Respond to incident
- Red Team: Document what worked
- White Cell: Score effectiveness

**Phase 4: Debrief** (30 minutes)
- Review timeline
- Discuss TTPs used
- Identify gaps
- Share lessons learned

**Scoring Criteria**:
- Time to detection
- Completeness of containment
- Evidence preservation
- Recovery success rate
- Documentation quality

**Deliverable**:
- Red Team attack report
- Blue Team incident report
- Lessons learned document
- Improved detection rules

---

### Scenario 9: Attack Vector Analysis

**Duration**: 90 minutes
**Difficulty**: Advanced
**Learning Objectives**:
- Understand initial access methods
- Analyze lateral movement
- Map attack kill chain

**Steps**:

1. **Initial Access Simulation** (20 minutes):
   - Research common vectors (phishing, RDP, exploit)
   - Simulate discovery method
   - Document entry point

2. **Kill Chain Mapping** (30 minutes):
   - Map simulation to MITRE ATT&CK framework
   - Identify each kill chain phase:
     - Reconnaissance: N/A (simulated)
     - Weaponization: Encryption preparation
     - Delivery: Manual execution (in real scenario: phishing)
     - Exploitation: N/A (simulated)
     - Installation: File creation
     - Command & Control: Simulated
     - Actions on Objectives: Encryption

3. **Prevention Mapping** (25 minutes):
   - For each kill chain phase, identify preventions
   - Document detection opportunities
   - List mitigation strategies

4. **Documentation** (15 minutes):
   - Create visual kill chain diagram
   - Map controls to each phase
   - Identify gaps

**Questions to Answer**:
1. At what phase is detection easiest?
2. What controls prevent initial access?
3. Where are detection gaps?
4. What additional controls are needed?

**Deliverable**:
- Kill chain diagram with controls mapped
- Gap analysis report
- Prevention recommendations

---

### Scenario 10: Forensic Analysis Deep Dive

**Duration**: 120 minutes
**Difficulty**: Advanced
**Learning Objectives**:
- Conduct digital forensics
- Analyze artifacts
- Timeline reconstruction

**Required Tools**:
- Filesystem timeline tools
- Log analysis tools
- Memory analysis (optional)

**Steps**:

1. **Evidence Collection** (20 minutes):
   - Create VM snapshot BEFORE simulation
   - Run encryption simulation
   - Create VM snapshot AFTER simulation
   - Collect:
     - File system metadata
     - System logs
     - Application logs
     - Process lists
     - Network connections

2. **Timeline Analysis** (30 minutes):
   - Create filesystem timeline
   - Identify first modified file
   - Map file modification sequence
   - Correlate with process events
   - Identify suspicious timestamps

3. **Artifact Analysis** (30 minutes):
   - Analyze encryption key file
   - Examine ransom note metadata
   - Review log entries
   - Check registry changes (Windows)
   - Inspect process execution history

4. **Attribution and IOCs** (20 minutes):
   - Extract unique IOCs
   - Create STIX/TAXII indicators
   - Document TTPs
   - Generate actionable intelligence

5. **Report Generation** (20 minutes):
   - Forensic findings report
   - Evidence documentation
   - IOC list
   - Recommendations

**Questions to Answer**:
1. What was the first file encrypted?
2. What was the encryption rate (files/minute)?
3. What artifacts were left behind?
4. How could this be detected faster?

**Deliverable**:
- Forensic analysis report
- Timeline visualization
- IOC package (STIX format)

---

## Red Team vs Blue Team Exercises

### Exercise 1: Stealth vs Detection

**Objective**: Test how stealthy ransomware can be vs. detection capabilities

**Red Team Challenge**:
- Encrypt files as slowly as possible to avoid detection
- Use legitimate tools where possible
- Avoid common IOCs

**Blue Team Challenge**:
- Detect even slow encryption
- Identify subtle anomalies
- Minimize dwell time

**Success Metrics**:
- Time to detection
- Number of files encrypted before detection
- False positive rate

---

### Exercise 2: Lateral Movement Simulation

**Objective**: Practice detecting ransomware spreading through network

**Setup**:
- Multiple VMs in isolated network
- Shared network drives
- Simulated domain environment

**Red Team**:
- Start on one system
- Simulate lateral movement to others
- Encrypt across multiple systems

**Blue Team**:
- Monitor network traffic
- Detect lateral movement
- Contain before spread

---

### Exercise 3: Data Exfiltration Detection

**Objective**: Detect data theft before encryption

**Red Team**:
- Identify "sensitive" files
- Simulate exfiltration
- Then encrypt

**Blue Team**:
- Monitor outbound traffic
- Detect abnormal data transfers
- Alert on exfiltration

---

## Assessment and Certification

### Knowledge Assessment

**Beginner Level Certification**:
Complete scenarios 1-3 and pass written exam covering:
- Basic ransomware mechanics
- Encryption fundamentals
- File recovery procedures
- Ransom note analysis

**Intermediate Level Certification**:
Complete scenarios 4-6 and demonstrate:
- IOC identification
- Incident response procedures
- Behavioral analysis
- Detection rule creation

**Advanced Level Certification**:
Complete scenarios 7-10 and deliver:
- Custom detection rules
- Forensic analysis report
- Red team exercise participation
- Kill chain analysis

### Practical Assessment

**Final Exercise**: Comprehensive incident simulation
- **Duration**: 4 hours
- **Format**: Individual or team
- **Scenario**: Surprise ransomware simulation with:
  - Unknown timing
  - Random file selection
  - Simulated network environment

**Requirements**:
1. Detect within specified timeframe
2. Properly contain
3. Preserve evidence
4. Successfully recover
5. Complete documentation
6. Present findings

**Passing Criteria**:
- Detection: < 15 minutes
- Containment: < 30 minutes
- Recovery: > 95% of files
- Documentation: Complete and accurate
- Presentation: Clear and professional

---

## Training Schedule Recommendations

### 1-Day Workshop
- Morning: Scenarios 1-3 (Beginner)
- Afternoon: Scenario 4 (Intermediate)
- Wrap-up: Q&A and resources

### 2-Day Workshop
- Day 1: Scenarios 1-4
- Day 2: Scenarios 5-6 + Red vs Blue

### 1-Week Course
- Day 1: Scenarios 1-3
- Day 2: Scenarios 4-5
- Day 3: Scenario 6
- Day 4: Scenarios 7-8
- Day 5: Assessment and certification

### Self-Paced Learning
- Complete scenarios at your own pace
- Document each scenario
- Build portfolio of work
- Request feedback from mentor

---

## Additional Resources

### Recommended Reading
- RANSOMWARE_KNOWLEDGE_BASE.md (included)
- MITRE ATT&CK for Enterprise
- NIST Cybersecurity Framework
- CISA Ransomware Guide

### Practice Environments
- Virtual machines (VMware, VirtualBox)
- Docker containers
- Cloud sandboxes (AWS, Azure)
- Cybersecurity labs (Hack The Box, TryHackMe)

### Community
- SANS Reading Room
- Cybersecurity forums
- Local security meetups
- Online communities (Reddit r/cybersecurity)

---

## Feedback and Improvement

After completing scenarios, please:
1. Document what worked well
2. Identify areas for improvement
3. Suggest new scenarios
4. Share lessons learned

---

**⚠️ Remember: All training must be conducted in authorized, isolated environments. Stay ethical, stay legal, stay safe.**

---

*Educational Ransomware Simulator Training Scenarios*
*Version 1.0 | Last Updated: 2025-01-15*
