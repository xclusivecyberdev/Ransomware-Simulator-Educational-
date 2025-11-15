# Educational Ransomware Simulator

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Purpose](https://img.shields.io/badge/purpose-Educational-orange)

> **⚠️ CRITICAL WARNING: FOR EDUCATIONAL AND AUTHORIZED SECURITY TRAINING ONLY ⚠️**

This is an **educational tool** designed for cybersecurity training, security awareness, and malware analysis education. It simulates ransomware behavior in a controlled, sandboxed environment to help security professionals, students, and organizations understand ransomware mechanics and develop effective defenses.

## 🎓 Educational Purpose

This simulator is designed for:

- **Cybersecurity Training**: Hands-on learning about ransomware behavior
- **Security Awareness**: Demonstrating the impact of ransomware attacks
- **Malware Analysis Education**: Understanding encryption mechanisms and attack patterns
- **Incident Response Training**: Practicing detection and response procedures
- **Detection Development**: Testing and improving security controls
- **Academic Research**: Studying ransomware mechanics in controlled environments

## ⚠️ Legal and Ethical Disclaimer

### IMPORTANT - READ BEFORE USE

**UNAUTHORIZED USE IS STRICTLY PROHIBITED AND MAY BE ILLEGAL**

By using this tool, you acknowledge that:

1. ✅ You will use this tool **ONLY** for authorized educational purposes
2. ✅ You have **EXPLICIT PERMISSION** to run this in your environment
3. ✅ You are operating in an **ISOLATED SANDBOX** environment
4. ✅ You understand the legal and ethical implications of ransomware simulation
5. ✅ You will **NOT** use this tool for malicious purposes

**Prohibited Uses:**
- ❌ Unauthorized access to computer systems
- ❌ Malicious encryption of files without permission
- ❌ Distribution as actual malware
- ❌ Any activity that violates computer fraud and abuse laws
- ❌ Testing on production systems without authorization
- ❌ Any illegal activity

**Violation of these terms may result in:**
- Civil liability
- Criminal prosecution under computer fraud laws (CFAA, etc.)
- Termination of employment or academic standing
- Severe legal consequences

## 🔒 Safety Features

This simulator includes multiple safety mechanisms:

1. **Ethical Guard**: Requires explicit acknowledgment before execution
2. **Sandbox Verification**: Checks for sandbox environment markers
3. **Isolated Operation**: Operates only within designated sandbox directory
4. **Educational Markers**: All outputs clearly marked as simulations
5. **Comprehensive Logging**: All actions logged for review
6. **Reversible Encryption**: Decryption keys always saved for recovery

## 🚀 Features

### Core Functionality

- **File Encryption Simulation**: Demonstrates symmetric and asymmetric encryption
- **Ransom Note Generation**: Creates educational ransom notes explaining the simulation
- **Decryption Key Management**: Secure key generation, storage, and recovery
- **Behavioral Analysis**: Logs and analyzes ransomware-like behaviors
- **IOC Generation**: Produces Indicators of Compromise for detection training
- **YARA Rule Generation**: Creates detection rules for security tools

### Educational Components

- **Detailed Documentation**: Comprehensive knowledge base on ransomware families
- **Attack Vector Analysis**: Documentation of common infection methods
- **Prevention Strategies**: Best practices for ransomware defense
- **Detection Techniques**: Methods for identifying ransomware activity
- **Incident Response**: Procedures for handling ransomware incidents

## 📋 Requirements

### System Requirements

- **Operating System**: Linux, macOS, or Windows
- **Python**: Version 3.8 or higher
- **Disk Space**: At least 100 MB for sandbox operations
- **Memory**: Minimum 512 MB RAM

### Python Dependencies

- `cryptography`: For encryption/decryption operations
- Standard library modules (os, sys, json, hashlib, logging, pathlib)

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ransomware-simulator-educational.git
cd ransomware-simulator-educational
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python ransomware_simulator.py --help
```

## 🎯 Usage

### Quick Start

#### Step 1: Set Up Sandbox Environment

Before running the simulator, you **MUST** create a sandbox marker:

```bash
# Create sandbox marker file
touch .sandbox_marker

# OR set environment variable
export RANSOMWARE_SANDBOX=true
```

#### Step 2: Run the Simulator

```bash
python ransomware_simulator.py
```

#### Step 3: Follow Interactive Menu

The simulator will:
1. Display ethical disclaimer (requires acknowledgment)
2. Verify sandbox environment
3. Present interactive menu with options

### Interactive Menu Options

```
1. Run full encryption simulation
   - Creates sample files
   - Encrypts files with AES-256
   - Generates ransom note
   - Creates encryption key

2. Run decryption (recovery)
   - Loads decryption key
   - Restores encrypted files
   - Demonstrates recovery process

3. Generate analysis reports
   - Behavioral analysis report
   - IOC report (JSON/CSV)
   - YARA detection rules

4. Create sample files
   - Generates test documents for encryption
   - Customizable number of files

5. Exit
   - Safely exits the simulator
```

### Example Session

```bash
$ python ransomware_simulator.py

======================================================================
   Educational Ransomware Simulator for Cybersecurity Training
======================================================================


═══════════════════════════════════════════════════════════════════════
                         ⚠️  ETHICAL DISCLAIMER ⚠️
═══════════════════════════════════════════════════════════════════════
[Disclaimer text displayed...]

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
```

## 📂 Project Structure

```
ransomware-simulator-educational/
│
├── ransomware_simulator.py       # Main simulator application
├── RANSOMWARE_KNOWLEDGE_BASE.md  # Comprehensive ransomware documentation
├── README.md                      # This file
├── requirements.txt               # Python dependencies
├── LICENSE                        # MIT License
│
├── sandbox/                       # Isolated simulation environment
│   ├── .sandbox_marker           # Sandbox verification marker
│   ├── sample_document_*.txt     # Sample files for encryption
│   ├── *.encrypted               # Encrypted files
│   ├── encryption_key.key        # Encryption/decryption key
│   ├── RANSOM_NOTE.txt           # Generated ransom note
│   │
│   └── reports/                  # Analysis reports
│       ├── behavioral_analysis.json
│       ├── iocs.json
│       └── detection_rule.yar
│
├── ransomware_simulation.log     # Detailed activity log
│
└── docs/                         # Additional documentation
    └── examples/                 # Usage examples
```

## 🔍 Understanding the Simulation

### Encryption Process

1. **Key Generation**:
   - Generates AES-256 encryption key (Fernet)
   - Saves key to `encryption_key.key`
   - Logs key generation behavior

2. **File Encryption**:
   - Reads original file content
   - Encrypts using AES-256 (Fernet implementation)
   - Saves as `filename.encrypted`
   - Deletes original file (simulating ransomware)
   - Logs each encryption event

3. **Ransom Note Creation**:
   - Generates educational ransom note
   - Includes simulation ID and timestamp
   - Provides decryption instructions
   - Clearly marked as educational simulation

4. **Behavioral Logging**:
   - Records all suspicious activities
   - Identifies ransomware-like patterns
   - Creates timeline of events

5. **IOC Generation**:
   - File-based indicators
   - Behavioral indicators
   - Exportable in multiple formats

### Decryption Process

1. **Key Loading**:
   - Reads encryption key from file
   - Initializes decryption engine

2. **File Decryption**:
   - Finds all `.encrypted` files
   - Decrypts using saved key
   - Restores original filenames
   - Removes encrypted versions

3. **Verification**:
   - Confirms successful decryption
   - Logs recovery events

## 📊 Analysis Reports

### Behavioral Analysis Report

**File**: `sandbox/reports/behavioral_analysis.json`

Contains:
- Simulation timeline
- All logged behaviors
- Identified suspicious patterns
- Attack technique analysis

**Example**:
```json
{
  "simulation_start": "2025-01-15T10:30:00",
  "simulation_end": "2025-01-15T10:32:15",
  "total_behaviors": 15,
  "behaviors": [
    {
      "timestamp": "2025-01-15T10:30:05",
      "type": "key_generation",
      "details": {
        "algorithm": "AES-256 (Fernet)",
        "key_size": "256-bit"
      }
    },
    {
      "timestamp": "2025-01-15T10:30:10",
      "type": "file_encryption",
      "details": {
        "filepath": "sandbox/sample_document_1.txt",
        "action": "encrypted"
      }
    }
  ],
  "suspicious_patterns": [
    "Rapid file encryption detected",
    "Ransom note creation detected",
    "Encryption key generation detected"
  ]
}
```

### IOC Report

**File**: `sandbox/reports/iocs.json`

Contains:
- File indicators (paths, hashes)
- Behavioral indicators
- Network indicators (for advanced simulations)
- Timestamps and severity levels

### YARA Detection Rule

**File**: `sandbox/reports/detection_rule.yar`

Generates YARA rule for detecting the simulator:

```yara
rule RansomSim_Educational_Simulation
{
    meta:
        description = "Educational ransomware simulator - RansomSim"
        author = "Cybersecurity Training Tool"
        date = "2025-01-15"
        simulation_id = "a1b2c3d4e5f6"
        severity = "informational"
        purpose = "training"

    strings:
        $ransom_note = "EDUCATIONAL SIMULATION" ascii
        $encrypted_ext = ".encrypted" ascii
        $key_file = "encryption_key.key" ascii

    condition:
        any of them
}
```

## 🧪 Training Scenarios

### Scenario 1: Basic Ransomware Simulation

**Objective**: Understand file encryption mechanics

1. Run encryption simulation
2. Examine encrypted files
3. Review ransom note
4. Analyze behavioral logs
5. Decrypt files using key

**Learning Outcomes**:
- File encryption process
- Importance of backups
- Ransom note tactics

### Scenario 2: Detection Training

**Objective**: Identify ransomware indicators

1. Run simulation with monitoring tools
2. Collect generated IOCs
3. Create detection rules
4. Test detection capabilities
5. Review YARA rules

**Learning Outcomes**:
- IOC identification
- Detection rule creation
- Security tool configuration

### Scenario 3: Incident Response Practice

**Objective**: Practice IR procedures

1. Simulate discovery of encryption
2. Isolate "infected" sandbox
3. Analyze behavioral reports
4. Attempt recovery
5. Document lessons learned

**Learning Outcomes**:
- IR procedures
- Forensic analysis
- Recovery techniques

### Scenario 4: Prevention Testing

**Objective**: Test defensive controls

1. Configure security controls
2. Run simulation
3. Verify controls block actions
4. Analyze gaps
5. Improve defenses

**Learning Outcomes**:
- Defense effectiveness
- Configuration best practices
- Gap identification

## 🔐 Security Best Practices

### Running the Simulator

1. **Always Use Virtual Machines**:
   - VMware, VirtualBox, or Hyper-V
   - Snapshot before running
   - Isolated from production networks

2. **Network Isolation**:
   - Disconnect from internet
   - Use host-only networking
   - No access to shared drives

3. **Sandbox Directory**:
   - Never run on important files
   - Use dedicated sandbox directory
   - Verify sandbox markers present

4. **Access Control**:
   - Limit who can run simulator
   - Require authorization
   - Audit all executions

5. **Documentation**:
   - Document all training sessions
   - Log who runs simulations
   - Maintain security awareness records

## 📚 Educational Resources

### Included Documentation

- **RANSOMWARE_KNOWLEDGE_BASE.md**: Comprehensive guide covering:
  - Common ransomware families (WannaCry, Ryuk, LockBit, etc.)
  - Attack vectors and kill chain
  - Encryption mechanisms
  - Detection and prevention strategies
  - Incident response procedures
  - Recovery techniques

### External Resources

- [CISA Ransomware Guide](https://www.cisa.gov/ransomware)
- [No More Ransom Project](https://www.nomoreransom.org/)
- [MITRE ATT&CK - Ransomware](https://attack.mitre.org/techniques/T1486/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

## 🛡️ Defense Recommendations

Based on this simulator, implement these defenses:

### 1. Backup Strategy (Critical)
- 3-2-1-1 rule: 3 copies, 2 media types, 1 off-site, 1 offline
- Regular testing
- Immutable/air-gapped backups

### 2. Email Security
- Anti-phishing training
- Email filtering
- Attachment sandboxing
- Link protection

### 3. Endpoint Protection
- EDR (Endpoint Detection & Response)
- Anti-malware
- Application whitelisting
- Behavioral monitoring

### 4. Network Security
- Segmentation
- Firewall rules
- IDS/IPS
- Network monitoring

### 5. Access Control
- Multi-factor authentication (MFA)
- Least privilege
- Privileged Access Management (PAM)
- Regular access reviews

### 6. Patch Management
- Automated patching
- Vulnerability scanning
- Prioritized remediation

### 7. User Training
- Security awareness
- Phishing simulations
- Incident reporting

## 🐛 Troubleshooting

### Issue: "Sandbox verification failed"

**Solution**:
```bash
# Create sandbox marker
touch .sandbox_marker

# OR set environment variable
export RANSOMWARE_SANDBOX=true
```

### Issue: "Permission denied" errors

**Solution**:
```bash
# Ensure proper permissions
chmod +x ransomware_simulator.py

# Run with appropriate user (not root)
python ransomware_simulator.py
```

### Issue: Encryption key not found

**Solution**:
- Ensure you've run encryption simulation first
- Check `sandbox/encryption_key.key` exists
- Verify sandbox directory path

### Issue: Import errors

**Solution**:
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Verify Python version
python --version  # Should be 3.8+
```

## 🤝 Contributing

This is an educational project. Contributions that enhance learning value are welcome:

- Additional ransomware family simulations
- Enhanced detection techniques
- Improved documentation
- Training scenarios
- Bug fixes

**Please Note**: All contributions must maintain the educational focus and ethical safeguards.

## 📄 License

MIT License - See LICENSE file for details

**Educational Use Restriction**: While this code is open source, it must only be used for authorized educational, training, and security research purposes.

## 🙏 Acknowledgments

This educational tool was created for cybersecurity training purposes, inspired by:

- Real-world ransomware incidents that demonstrate the need for better security awareness
- Cybersecurity educators who need hands-on training tools
- Security researchers studying malware behaviors
- Organizations building ransomware defenses

## 📧 Contact & Support

For educational use questions or support:

- Open an issue on GitHub
- Consult the RANSOMWARE_KNOWLEDGE_BASE.md
- Review included documentation

## ⚖️ Responsible Disclosure

If you discover any security issues with this simulator itself (ironic, but possible):

1. Do NOT open a public issue
2. Contact maintainers privately
3. Allow time for fix before disclosure
4. Practice responsible disclosure

## 🎓 Learning Objectives Summary

After using this simulator, you should be able to:

- ✅ Explain how ransomware encrypts files
- ✅ Identify indicators of ransomware activity
- ✅ Describe the ransomware kill chain
- ✅ Create detection rules (YARA)
- ✅ Perform basic incident response
- ✅ Implement prevention strategies
- ✅ Understand the importance of backups
- ✅ Recognize different ransomware families
- ✅ Analyze behavioral patterns
- ✅ Generate and use IOCs

## 🔄 Version History

- **v1.0.0** (2025-01-15): Initial release
  - Core encryption/decryption simulation
  - Behavioral analysis
  - IOC generation
  - Comprehensive documentation
  - Ethical safeguards

---

## ⚠️ FINAL WARNING

**This tool simulates dangerous malware behavior. Use responsibly and only in authorized, isolated environments.**

**Remember**:
- Ransomware destroys lives and businesses
- Real ransomware is NOT a game
- Always operate ethically and legally
- Use this knowledge to DEFEND, not to ATTACK

**Stay safe. Stay ethical. Stay legal.**

---

*Educational Ransomware Simulator - For Learning, Not for Harm*

*Version 1.0.0 | Last Updated: 2025-01-15*
