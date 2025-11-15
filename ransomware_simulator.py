#!/usr/bin/env python3
"""
Educational Ransomware Simulator
==================================

⚠️  WARNING: FOR EDUCATIONAL AND CYBERSECURITY TRAINING PURPOSES ONLY ⚠️

This tool is designed EXCLUSIVELY for:
- Cybersecurity education and training
- Security awareness demonstrations
- Malware analysis research
- Penetration testing in authorized environments
- Development of detection and prevention mechanisms

UNAUTHORIZED USE IS STRICTLY PROHIBITED AND MAY BE ILLEGAL.

This simulator must ONLY be used in isolated, sandboxed environments.
"""

import os
import sys
import json
import hashlib
import secrets
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2
from cryptography.hazmat.backends import default_backend

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('ransomware_simulation.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class EthicalGuard:
    """Enforces ethical usage and sandboxing requirements."""

    REQUIRED_DISCLAIMER = """
    ═══════════════════════════════════════════════════════════════════════
                         ⚠️  ETHICAL DISCLAIMER ⚠️
    ═══════════════════════════════════════════════════════════════════════

    This is an EDUCATIONAL ransomware simulator for cybersecurity training.

    By using this tool, you acknowledge that:

    1. This tool is for AUTHORIZED EDUCATIONAL PURPOSES ONLY
    2. You have EXPLICIT PERMISSION to run this in your environment
    3. You are operating in an ISOLATED SANDBOX environment
    4. You understand the legal and ethical implications
    5. UNAUTHORIZED use may violate computer fraud and abuse laws

    Intended uses:
    ✓ Cybersecurity training and education
    ✓ Security awareness demonstrations
    ✓ Malware analysis research
    ✓ Authorized penetration testing
    ✓ Detection mechanism development

    Prohibited uses:
    ✗ Unauthorized access to computer systems
    ✗ Malicious encryption of files without permission
    ✗ Distribution of malware
    ✗ Any illegal activity

    ═══════════════════════════════════════════════════════════════════════
    """

    @staticmethod
    def require_acknowledgment() -> bool:
        """Require user acknowledgment of ethical guidelines."""
        print(EthicalGuard.REQUIRED_DISCLAIMER)
        print("\nType 'I ACKNOWLEDGE - EDUCATIONAL USE ONLY' to continue:")
        response = input("> ").strip()

        if response == "I ACKNOWLEDGE - EDUCATIONAL USE ONLY":
            logger.info("Ethical disclaimer acknowledged by user")
            return True
        else:
            logger.warning("Ethical disclaimer not acknowledged - exiting")
            print("\n❌ Acknowledgment not received. Exiting for safety.")
            return False

    @staticmethod
    def verify_sandbox() -> bool:
        """Verify that the tool is running in a sandbox environment."""
        sandbox_indicators = {
            'RANSOMWARE_SANDBOX': os.getenv('RANSOMWARE_SANDBOX'),
            'TRAINING_MODE': os.getenv('TRAINING_MODE'),
            'sandbox_marker': Path('.sandbox_marker').exists(),
            'isolated_env_marker': Path('.isolated_environment').exists()
        }

        logger.info(f"Sandbox verification: {sandbox_indicators}")

        # Check for any sandbox indicator
        if any(sandbox_indicators.values()):
            print("✓ Sandbox environment detected")
            return True

        print("\n⚠️  WARNING: No sandbox environment detected!")
        print("This tool should ONLY be run in isolated environments.")
        print("\nTo proceed, you must:")
        print("1. Ensure you're in an isolated VM or container")
        print("2. Create a .sandbox_marker file in the current directory")
        print("3. OR set environment variable: RANSOMWARE_SANDBOX=true")

        return False


class EncryptionEngine:
    """Handles file encryption and decryption operations."""

    ENCRYPTED_EXTENSION = '.encrypted'
    KEY_FILE = 'encryption_key.key'

    def __init__(self):
        self.key: Optional[bytes] = None
        self.cipher: Optional[Fernet] = None
        self.encrypted_files: List[str] = []

    def generate_key(self) -> bytes:
        """Generate a new encryption key."""
        self.key = Fernet.generate_key()
        logger.info("New encryption key generated")
        return self.key

    def save_key(self, filepath: str = KEY_FILE) -> None:
        """Save the encryption key to a file."""
        if not self.key:
            raise ValueError("No key to save. Generate a key first.")

        with open(filepath, 'wb') as key_file:
            key_file.write(self.key)
        logger.info(f"Encryption key saved to {filepath}")

    def load_key(self, filepath: str = KEY_FILE) -> bytes:
        """Load an encryption key from a file."""
        with open(filepath, 'rb') as key_file:
            self.key = key_file.read()
        self.cipher = Fernet(self.key)
        logger.info(f"Encryption key loaded from {filepath}")
        return self.key

    def encrypt_file(self, filepath: str) -> bool:
        """
        Encrypt a single file.

        Args:
            filepath: Path to the file to encrypt

        Returns:
            True if successful, False otherwise
        """
        try:
            if not self.key:
                self.generate_key()
                self.cipher = Fernet(self.key)

            # Read original file
            with open(filepath, 'rb') as f:
                file_data = f.read()

            # Encrypt data
            encrypted_data = self.cipher.encrypt(file_data)

            # Write encrypted file
            encrypted_filepath = filepath + self.ENCRYPTED_EXTENSION
            with open(encrypted_filepath, 'wb') as f:
                f.write(encrypted_data)

            # Remove original file
            os.remove(filepath)

            self.encrypted_files.append(encrypted_filepath)
            logger.info(f"File encrypted: {filepath} -> {encrypted_filepath}")
            return True

        except Exception as e:
            logger.error(f"Error encrypting file {filepath}: {e}")
            return False

    def decrypt_file(self, encrypted_filepath: str) -> bool:
        """
        Decrypt a single file.

        Args:
            encrypted_filepath: Path to the encrypted file

        Returns:
            True if successful, False otherwise
        """
        try:
            if not self.cipher:
                raise ValueError("No decryption key loaded")

            # Read encrypted file
            with open(encrypted_filepath, 'rb') as f:
                encrypted_data = f.read()

            # Decrypt data
            decrypted_data = self.cipher.decrypt(encrypted_data)

            # Restore original filename
            original_filepath = encrypted_filepath.replace(self.ENCRYPTED_EXTENSION, '')

            # Write decrypted file
            with open(original_filepath, 'wb') as f:
                f.write(decrypted_data)

            # Remove encrypted file
            os.remove(encrypted_filepath)

            logger.info(f"File decrypted: {encrypted_filepath} -> {original_filepath}")
            return True

        except Exception as e:
            logger.error(f"Error decrypting file {encrypted_filepath}: {e}")
            return False

    def get_file_hash(self, filepath: str) -> str:
        """Calculate SHA-256 hash of a file."""
        sha256_hash = hashlib.sha256()
        with open(filepath, 'rb') as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()


class RansomNoteGenerator:
    """Generates educational ransom notes for simulation."""

    TEMPLATES = {
        'educational': """
╔══════════════════════════════════════════════════════════════════╗
║                    🔒 EDUCATIONAL SIMULATION 🔒                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  This is a SIMULATED ransomware attack for training purposes.   ║
║                                                                  ║
║  Your files have been encrypted as part of a cybersecurity      ║
║  training exercise.                                              ║
║                                                                  ║
║  Simulation ID: {simulation_id}                                  ║
║  Timestamp: {timestamp}                                          ║
║  Files Encrypted: {file_count}                                   ║
║                                                                  ║
║  To decrypt your files, use the decryption key that was         ║
║  generated during this simulation.                               ║
║                                                                  ║
║  Decryption Key Location: {key_location}                         ║
║                                                                  ║
║  ⚠️  LEARNING OBJECTIVES:                                        ║
║  • Understand ransomware attack patterns                        ║
║  • Learn about file encryption mechanisms                       ║
║  • Practice incident response procedures                        ║
║  • Identify indicators of compromise (IoCs)                     ║
║                                                                  ║
║  This simulation demonstrates why backups and security           ║
║  awareness are critical for ransomware prevention.              ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

⚠️  THIS IS A TRAINING SIMULATION - NOT A REAL ATTACK ⚠️
""",
        'realistic': """
╔══════════════════════════════════════════════════════════════════╗
║                    ⚠️  YOUR FILES ARE ENCRYPTED ⚠️               ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  [SIMULATION - Educational Purpose Only]                         ║
║                                                                  ║
║  What happened to your files?                                    ║
║  • All your important files have been encrypted                 ║
║  • Documents, photos, databases are now inaccessible            ║
║  • Only we can decrypt your files                               ║
║                                                                  ║
║  This simulation mimics real ransomware behavior:               ║
║  • File encryption: {encryption_algo}                            ║
║  • Files affected: {file_count}                                  ║
║  • Simulation variant: {variant_name}                            ║
║                                                                  ║
║  In a real attack, victims would be instructed to:              ║
║  • Pay a ransom (typically in cryptocurrency)                   ║
║  • Contact attackers through TOR network                        ║
║  • Meet a payment deadline                                       ║
║                                                                  ║
║  TRAINING NOTE:                                                  ║
║  This demonstrates why prevention is critical:                   ║
║  ✓ Regular backups (3-2-1 rule)                                 ║
║  ✓ Security awareness training                                  ║
║  ✓ Email filtering and web protection                           ║
║  ✓ Endpoint detection and response (EDR)                        ║
║  ✓ Network segmentation                                         ║
║                                                                  ║
║  Simulation ID: {simulation_id}                                  ║
║  Generated: {timestamp}                                          ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

🎓 EDUCATIONAL SIMULATION - Learn, Don't Panic! 🎓
"""}

    def generate_note(
        self,
        template: str = 'educational',
        file_count: int = 0,
        simulation_id: str = None,
        key_location: str = 'encryption_key.key',
        variant_name: str = 'Generic Simulator'
    ) -> str:
        """Generate a ransom note from a template."""

        if simulation_id is None:
            simulation_id = secrets.token_hex(8)

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')

        note = self.TEMPLATES.get(template, self.TEMPLATES['educational'])

        return note.format(
            simulation_id=simulation_id,
            timestamp=timestamp,
            file_count=file_count,
            key_location=key_location,
            encryption_algo='AES-256 (Fernet)',
            variant_name=variant_name
        )

    def save_note(self, note: str, filepath: str = 'RANSOM_NOTE.txt') -> None:
        """Save ransom note to file."""
        with open(filepath, 'w') as f:
            f.write(note)
        logger.info(f"Ransom note saved to {filepath}")


class BehavioralAnalyzer:
    """Analyzes and logs ransomware-like behaviors for detection training."""

    def __init__(self):
        self.behaviors: List[Dict] = []
        self.start_time = datetime.now()

    def log_behavior(self, behavior_type: str, details: Dict) -> None:
        """Log a specific behavior."""
        behavior = {
            'timestamp': datetime.now().isoformat(),
            'type': behavior_type,
            'details': details
        }
        self.behaviors.append(behavior)
        logger.info(f"Behavior logged: {behavior_type}")

    def get_behavioral_report(self) -> Dict:
        """Generate a behavioral analysis report."""
        return {
            'simulation_start': self.start_time.isoformat(),
            'simulation_end': datetime.now().isoformat(),
            'total_behaviors': len(self.behaviors),
            'behaviors': self.behaviors,
            'suspicious_patterns': self._identify_patterns()
        }

    def _identify_patterns(self) -> List[str]:
        """Identify ransomware-like patterns."""
        patterns = []

        # Check for rapid file modifications
        file_ops = [b for b in self.behaviors if b['type'] == 'file_encryption']
        if len(file_ops) > 5:
            patterns.append("Rapid file encryption detected")

        # Check for ransom note creation
        note_creation = [b for b in self.behaviors if b['type'] == 'ransom_note_created']
        if note_creation:
            patterns.append("Ransom note creation detected")

        # Check for key generation
        key_gen = [b for b in self.behaviors if b['type'] == 'key_generation']
        if key_gen:
            patterns.append("Encryption key generation detected")

        return patterns


class IOCGenerator:
    """Generates Indicators of Compromise for detection training."""

    def __init__(self, simulation_id: str):
        self.simulation_id = simulation_id
        self.iocs: Dict = {
            'file_indicators': [],
            'behavioral_indicators': [],
            'network_indicators': [],
            'registry_indicators': [],
            'process_indicators': []
        }

    def add_file_ioc(self, filepath: str, hash_value: str, description: str) -> None:
        """Add a file-based IOC."""
        self.iocs['file_indicators'].append({
            'type': 'file',
            'filepath': filepath,
            'hash': hash_value,
            'description': description,
            'timestamp': datetime.now().isoformat()
        })

    def add_behavioral_ioc(self, behavior: str, severity: str) -> None:
        """Add a behavioral IOC."""
        self.iocs['behavioral_indicators'].append({
            'type': 'behavior',
            'behavior': behavior,
            'severity': severity,
            'timestamp': datetime.now().isoformat()
        })

    def generate_yara_rule(self, rule_name: str) -> str:
        """Generate a YARA rule for the simulation."""
        return f"""
rule {rule_name}_Educational_Simulation
{{
    meta:
        description = "Educational ransomware simulator - {rule_name}"
        author = "Cybersecurity Training Tool"
        date = "{datetime.now().strftime('%Y-%m-%d')}"
        simulation_id = "{self.simulation_id}"
        severity = "informational"
        purpose = "training"

    strings:
        $ransom_note = "EDUCATIONAL SIMULATION" ascii
        $encrypted_ext = ".encrypted" ascii
        $key_file = "encryption_key.key" ascii

    condition:
        any of them
}}
"""

    def export_iocs(self, format: str = 'json') -> str:
        """Export IOCs in specified format."""
        if format == 'json':
            return json.dumps({
                'simulation_id': self.simulation_id,
                'generated': datetime.now().isoformat(),
                'iocs': self.iocs
            }, indent=2)
        elif format == 'csv':
            # Simple CSV format
            lines = ['type,indicator,description,timestamp']
            for category, indicators in self.iocs.items():
                for ioc in indicators:
                    line = f"{category},{ioc.get('filepath', ioc.get('behavior', 'N/A'))},{ioc.get('description', 'N/A')},{ioc['timestamp']}"
                    lines.append(line)
            return '\n'.join(lines)
        else:
            return str(self.iocs)


class RansomwareSimulator:
    """Main ransomware simulator class."""

    def __init__(self, sandbox_path: str = './sandbox'):
        self.sandbox_path = Path(sandbox_path)
        self.simulation_id = secrets.token_hex(8)
        self.encryption_engine = EncryptionEngine()
        self.note_generator = RansomNoteGenerator()
        self.behavioral_analyzer = BehavioralAnalyzer()
        self.ioc_generator = IOCGenerator(self.simulation_id)

        logger.info(f"Ransomware Simulator initialized - ID: {self.simulation_id}")

    def setup_sandbox(self) -> bool:
        """Create and verify sandbox environment."""
        try:
            self.sandbox_path.mkdir(exist_ok=True)

            # Create sandbox marker
            marker_file = self.sandbox_path / '.sandbox_marker'
            marker_file.touch()

            logger.info(f"Sandbox created at {self.sandbox_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to setup sandbox: {e}")
            return False

    def create_sample_files(self, count: int = 10) -> List[str]:
        """Create sample files for encryption demonstration."""
        sample_files = []

        for i in range(count):
            filename = self.sandbox_path / f"sample_document_{i}.txt"
            content = f"""
This is a sample document #{i} for ransomware simulation training.

Created: {datetime.now().isoformat()}
Simulation ID: {self.simulation_id}

This file demonstrates how ransomware encrypts files in a system.
In a real attack, this could be:
- Important business documents
- Personal photos
- Database files
- Configuration files

Learn to protect your data with:
✓ Regular backups
✓ Security awareness
✓ Updated antivirus
✓ Network segmentation
"""
            filename.write_text(content)
            sample_files.append(str(filename))

        logger.info(f"Created {count} sample files in sandbox")
        return sample_files

    def run_encryption_simulation(self, target_files: List[str] = None) -> Dict:
        """
        Run the encryption simulation.

        Args:
            target_files: List of files to encrypt (must be in sandbox)

        Returns:
            Simulation results dictionary
        """
        logger.info("Starting encryption simulation")

        # Generate encryption key
        self.encryption_engine.generate_key()
        self.behavioral_analyzer.log_behavior('key_generation', {
            'algorithm': 'AES-256 (Fernet)',
            'key_size': '256-bit'
        })

        # Save key
        key_path = self.sandbox_path / 'encryption_key.key'
        self.encryption_engine.save_key(str(key_path))

        # Encrypt files
        encrypted_count = 0
        if target_files:
            for filepath in target_files:
                # Verify file is in sandbox
                if not str(Path(filepath).resolve()).startswith(str(self.sandbox_path.resolve())):
                    logger.warning(f"Skipping file outside sandbox: {filepath}")
                    continue

                if self.encryption_engine.encrypt_file(filepath):
                    encrypted_count += 1
                    self.behavioral_analyzer.log_behavior('file_encryption', {
                        'filepath': filepath,
                        'action': 'encrypted'
                    })

                    # Add IOC
                    self.ioc_generator.add_file_ioc(
                        filepath + '.encrypted',
                        'SHA256_HASH_PLACEHOLDER',
                        'File encrypted by educational simulator'
                    )

        # Generate ransom note
        note = self.note_generator.generate_note(
            template='educational',
            file_count=encrypted_count,
            simulation_id=self.simulation_id,
            key_location=str(key_path)
        )

        note_path = self.sandbox_path / 'RANSOM_NOTE.txt'
        self.note_generator.save_note(note, str(note_path))
        self.behavioral_analyzer.log_behavior('ransom_note_created', {
            'location': str(note_path)
        })

        # Add behavioral IOCs
        self.ioc_generator.add_behavioral_ioc(
            f"Rapid encryption of {encrypted_count} files",
            'high'
        )
        self.ioc_generator.add_behavioral_ioc(
            "Ransom note creation",
            'critical'
        )

        results = {
            'simulation_id': self.simulation_id,
            'files_encrypted': encrypted_count,
            'key_location': str(key_path),
            'ransom_note_location': str(note_path),
            'timestamp': datetime.now().isoformat()
        }

        logger.info(f"Encryption simulation complete: {encrypted_count} files encrypted")
        return results

    def run_decryption(self, key_path: str = None) -> Dict:
        """
        Run the decryption process.

        Args:
            key_path: Path to encryption key file

        Returns:
            Decryption results dictionary
        """
        logger.info("Starting decryption process")

        if key_path is None:
            key_path = self.sandbox_path / 'encryption_key.key'

        # Load key
        self.encryption_engine.load_key(str(key_path))

        # Find encrypted files
        encrypted_files = list(self.sandbox_path.glob(f"*{EncryptionEngine.ENCRYPTED_EXTENSION}"))

        # Decrypt files
        decrypted_count = 0
        for filepath in encrypted_files:
            if self.encryption_engine.decrypt_file(str(filepath)):
                decrypted_count += 1
                self.behavioral_analyzer.log_behavior('file_decryption', {
                    'filepath': str(filepath),
                    'action': 'decrypted'
                })

        results = {
            'files_decrypted': decrypted_count,
            'timestamp': datetime.now().isoformat()
        }

        logger.info(f"Decryption complete: {decrypted_count} files decrypted")
        return results

    def generate_reports(self) -> None:
        """Generate all analysis reports."""
        reports_dir = self.sandbox_path / 'reports'
        reports_dir.mkdir(exist_ok=True)

        # Behavioral analysis report
        behavioral_report = self.behavioral_analyzer.get_behavioral_report()
        with open(reports_dir / 'behavioral_analysis.json', 'w') as f:
            json.dump(behavioral_report, f, indent=2)

        # IOC report
        ioc_report = self.ioc_generator.export_iocs('json')
        with open(reports_dir / 'iocs.json', 'w') as f:
            f.write(ioc_report)

        # YARA rule
        yara_rule = self.ioc_generator.generate_yara_rule('RansomSim')
        with open(reports_dir / 'detection_rule.yar', 'w') as f:
            f.write(yara_rule)

        logger.info(f"Reports generated in {reports_dir}")
        print(f"\n📊 Reports generated in: {reports_dir}")


def main():
    """Main entry point for the simulator."""
    print("=" * 70)
    print("   Educational Ransomware Simulator for Cybersecurity Training")
    print("=" * 70)
    print()

    # Ethical checks
    if not EthicalGuard.require_acknowledgment():
        sys.exit(1)

    if not EthicalGuard.verify_sandbox():
        print("\n⚠️  Sandbox verification failed.")
        print("Create .sandbox_marker file or set RANSOMWARE_SANDBOX=true")
        sys.exit(1)

    print("\n✓ Ethical checks passed")
    print("✓ Sandbox verified")
    print()

    # Initialize simulator
    simulator = RansomwareSimulator()
    simulator.setup_sandbox()

    # Menu
    while True:
        print("\n" + "=" * 70)
        print("SIMULATION MENU")
        print("=" * 70)
        print("1. Run full encryption simulation")
        print("2. Run decryption (recovery)")
        print("3. Generate analysis reports")
        print("4. Create sample files")
        print("5. Exit")
        print()

        choice = input("Select option: ").strip()

        if choice == '1':
            print("\n🔒 Running encryption simulation...")
            # Create sample files first
            sample_files = simulator.create_sample_files(10)
            results = simulator.run_encryption_simulation(sample_files)
            print(f"\n✓ Simulation complete!")
            print(f"  - Files encrypted: {results['files_encrypted']}")
            print(f"  - Key saved to: {results['key_location']}")
            print(f"  - Ransom note: {results['ransom_note_location']}")

        elif choice == '2':
            print("\n🔓 Running decryption...")
            results = simulator.run_decryption()
            print(f"\n✓ Decryption complete!")
            print(f"  - Files decrypted: {results['files_decrypted']}")

        elif choice == '3':
            print("\n📊 Generating analysis reports...")
            simulator.generate_reports()

        elif choice == '4':
            count = input("Number of sample files to create (default: 10): ").strip()
            count = int(count) if count.isdigit() else 10
            files = simulator.create_sample_files(count)
            print(f"\n✓ Created {len(files)} sample files in sandbox")

        elif choice == '5':
            print("\n👋 Exiting simulator. Stay safe!")
            break
        else:
            print("❌ Invalid option")


if __name__ == '__main__':
    main()
