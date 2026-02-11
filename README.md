# 🔐 Secure Voting Integrity System (Research Prototype)

## 📌 Overview

This project is a web-based research prototype designed to demonstrate 
vote integrity and auditability using cryptographic hashing, 
blockchain-inspired hash chaining, and Merkle Tree verification.

It is NOT a production voting system. It is designed for controlled 
environment experimentation and integrity analysis.

---

## 🎯 Objectives

- Ensure vote immutability using SHA-256 hashing
- Prevent double voting (session-based control)
- Implement blockchain-style hash chaining
- Detect tampering through integrity verification
- Use Merkle Trees for efficient global audit validation
- Provide a clean audit dashboard interface

---

## 🏗 System Architecture

1. User casts vote via web interface.
2. Vote is hashed using SHA-256.
3. Vote hash is added to blockchain structure:
   - Each block contains:
     - Candidate hash
     - Previous block hash
     - Current block hash
4. Merkle Tree is constructed from vote hashes.
5. Integrity verification recomputes hashes to detect tampering.

---

## 🔒 Security Mechanisms Implemented

- SHA-256 cryptographic hashing
- Hash chaining (blockchain-style immutability)
- Merkle Tree root verification
- Integrity recomputation logic
- Session-based one-vote-per-user restriction

---

## ⚠️ Threat Model (What This Prototype Handles)

✔ Post-storage vote modification detection  
✔ Hash-chain corruption detection  
✔ Merkle root mismatch detection  
✔ Duplicate voting prevention (session-based)

---

## ❌ Out of Scope (Not Implemented)

- National-scale deployment
- Biometric identity verification
- Coercion resistance
- Distributed server consensus
- Production-grade security hardening

---

## 🛠 Technology Stack

- Backend: Python
- Framework: Flask
- Frontend: HTML + CSS
- Cryptography: hashlib (SHA-256)

---

## 🚀 How to Run Locally

```bash
python app.py
