# Quick Start Guide
## Educational Ransomware Simulator

---

**⚠️ WARNING: Use only in isolated, authorized environments**

---

## 5-Minute Quick Start

### Step 1: Install (2 minutes)

```bash
# Clone or download the repository
cd ransomware-simulator-educational

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Setup Sandbox (1 minute)

```bash
# Create sandbox marker (required for safety)
touch .sandbox_marker

# OR set environment variable
export RANSOMWARE_SANDBOX=true
```

### Step 3: Run Simulator (2 minutes)

```bash
# Start the simulator
python ransomware_simulator.py

# Follow prompts:
# 1. Read and acknowledge ethical disclaimer
# 2. Type: I ACKNOWLEDGE - EDUCATIONAL USE ONLY
# 3. Select option 1 (Run full encryption simulation)
```

---

## What You'll See

### Ethical Disclaimer
```
═══════════════════════════════════════════════════════════════════════
                         ⚠️  ETHICAL DISCLAIMER ⚠️
═══════════════════════════════════════════════════════════════════════

This is an EDUCATIONAL ransomware simulator for cybersecurity training.
[...full disclaimer text...]

Type 'I ACKNOWLEDGE - EDUCATIONAL USE ONLY' to continue:
> I ACKNOWLEDGE - EDUCATIONAL USE ONLY
```

### Simulation Menu
```
======================================================================
SIMULATION MENU
======================================================================
1. Run full encryption simulation
2. Run decryption (recovery)
3. Generate analysis reports
4. Create sample files
5. Exit

Select option: 1
```

### Simulation Results
```
🔒 Running encryption simulation...

✓ Simulation complete!
  - Files encrypted: 10
  - Key saved to: sandbox/encryption_key.key
  - Ransom note: sandbox/RANSOM_NOTE.txt
```

---

## Common Commands

### Run Full Simulation
```bash
python ransomware_simulator.py
# Select option 1
```

### Decrypt Files
```bash
python ransomware_simulator.py
# Select option 2
```

### Generate Reports
```bash
python ransomware_simulator.py
# Select option 3
# Reports saved to: sandbox/reports/
```

---

## File Locations

After running a simulation, you'll find:

```
sandbox/
├── .sandbox_marker              # Safety marker
├── sample_document_0.txt.encrypted  # Encrypted files
├── sample_document_1.txt.encrypted
├── ...
├── encryption_key.key           # Decryption key (keep safe!)
├── RANSOM_NOTE.txt             # Generated ransom note
└── reports/
    ├── behavioral_analysis.json  # Behavior log
    ├── iocs.json                # Indicators of Compromise
    └── detection_rule.yar       # YARA detection rule
```

---

## Quick Troubleshooting

### Problem: "Sandbox verification failed"
```bash
# Solution: Create sandbox marker
touch .sandbox_marker
```

### Problem: "Module 'cryptography' not found"
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

### Problem: "Permission denied"
```bash
# Solution: Make executable
chmod +x ransomware_simulator.py
```

### Problem: Can't decrypt files
```bash
# Solution: Ensure encryption key exists
ls sandbox/encryption_key.key

# If missing, encryption wasn't run first
# Run option 1 before option 2
```

---

## Safety Reminders

### ✅ DO:
- Run in isolated VM or container
- Create VM snapshots before running
- Keep detailed documentation
- Use for learning and training
- Share knowledge with others

### ❌ DON'T:
- Run on production systems
- Use outside sandbox directory
- Distribute as actual malware
- Test on unauthorized systems
- Use for malicious purposes

---

## Next Steps

1. **Explore**: Try all menu options
2. **Analyze**: Review generated reports
3. **Learn**: Read RANSOMWARE_KNOWLEDGE_BASE.md
4. **Practice**: Complete TRAINING_SCENARIOS.md
5. **Share**: Teach others what you learned

---

## Need Help?

- **Documentation**: See README.md for full documentation
- **Training**: See TRAINING_SCENARIOS.md for guided exercises
- **Knowledge**: See RANSOMWARE_KNOWLEDGE_BASE.md for ransomware info
- **Issues**: Check GitHub issues or create new one

---

## Example Session

```bash
$ python ransomware_simulator.py
======================================================================
   Educational Ransomware Simulator for Cybersecurity Training
======================================================================

[Ethical disclaimer displayed]

Type 'I ACKNOWLEDGE - EDUCATIONAL USE ONLY' to continue:
> I ACKNOWLEDGE - EDUCATIONAL USE ONLY

✓ Sandbox environment detected
✓ Ethical checks passed
✓ Sandbox verified

======================================================================
SIMULATION MENU
======================================================================
1. Run full encryption simulation
2. Run decryption (recovery)
3. Generate analysis reports
4. Create sample files
5. Exit

Select option: 1

🔒 Running encryption simulation...

✓ Simulation complete!
  - Files encrypted: 10
  - Key saved to: sandbox/encryption_key.key
  - Ransom note: sandbox/RANSOM_NOTE.txt

Select option: 3

📊 Generating analysis reports...

📊 Reports generated in: sandbox/reports

Select option: 2

🔓 Running decryption...

✓ Decryption complete!
  - Files decrypted: 10

Select option: 5

👋 Exiting simulator. Stay safe!
```

---

## Learning Path

### Beginner (Week 1)
1. Run basic encryption/decryption
2. Read ransom notes
3. Review behavioral logs
4. Complete beginner scenarios

### Intermediate (Week 2-3)
1. Analyze IOCs
2. Create detection rules
3. Practice incident response
4. Study ransomware families

### Advanced (Week 4+)
1. Build custom YARA rules
2. Develop SIEM correlations
3. Red vs Blue exercises
4. Forensic analysis

---

## Key Concepts to Understand

### Encryption
- **AES-256**: Fast symmetric encryption for file content
- **Key Management**: How encryption keys are generated and stored
- **File Targeting**: Which files ransomware typically encrypts

### Detection
- **IOCs**: File paths, hashes, behaviors that indicate compromise
- **Behavioral Analysis**: Patterns that suggest ransomware activity
- **YARA Rules**: Signature-based detection for malware

### Response
- **Containment**: Isolating infected systems
- **Eradication**: Removing malware completely
- **Recovery**: Restoring encrypted files from backups or keys

### Prevention
- **Backups**: 3-2-1-1 rule (most important!)
- **Email Security**: Blocking phishing and malicious attachments
- **Access Control**: Limiting permissions and using MFA
- **Patching**: Keeping systems updated

---

## Resources

### Included in This Repository
- `README.md` - Full documentation
- `RANSOMWARE_KNOWLEDGE_BASE.md` - Ransomware encyclopedia
- `TRAINING_SCENARIOS.md` - Hands-on exercises
- `ransomware_simulator.py` - Main simulator

### External Resources
- [CISA Ransomware Guide](https://www.cisa.gov/ransomware)
- [No More Ransom](https://www.nomoreransom.org/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [SANS Reading Room](https://www.sans.org/reading-room/)

---

**🎓 Happy Learning! Remember: Use this knowledge to defend, never to attack.**

---

*Quick Start Guide - Educational Ransomware Simulator*
*Version 1.0 | Last Updated: 2025-01-15*
