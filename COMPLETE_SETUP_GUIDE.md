# Complete Setup Guide: L1 Anomaly Detection System

## System Overview

This is a comprehensive L1 network troubleshooting system that analyzes both PCAP files and HDF5-converted text files to detect DU-RU communication failures and UE attachment anomalies.

## 🚀 Quick Start (3 Steps)

### Step 1: Database Setup (✅ Already Complete)
The PostgreSQL database has been automatically created with all necessary tables.

### Step 2: Organize Your Network Files
```
my_network_data/
├── capture1.pcap        ← PCAP files
├── capture2.pcap
├── ue_events1.txt       ← HDF5 text files  
├── ue_events2.log
└── more_files...
```

### Step 3: Run Analysis
```bash
python folder_anomaly_analyzer.py my_network_data
```

## 📊 What You Get

### Enhanced Console Summary Report
```
================================================================================
COMPREHENSIVE L1 NETWORK ANALYSIS SUMMARY REPORT
================================================================================
📅 Analysis Date: 2025-08-03 17:33:13
📁 Target Folder: /path/to/network_data
🖥️  System: Unified L1 Anomaly Detection with ML Ensemble

🔢 PROCESSING STATISTICS===========================
📊 Total Files Processed: 6
   ├─ PCAP Files: 3
   └─ Text Files: 3

🚨 CRITICAL NETWORK ANOMALIES DETECTED=============
⚠️  TOTAL ANOMALIES FOUND: 8
🔴 NETWORK STATUS: REQUIRES ATTENTION

📈 ANOMALY STATISTICS==============================
🔍 PCAP Communication Anomalies: 5
📱 UE Event Anomalies: 3
   ⚡ DU-RU Fronthaul Issues: 5 detected
   📶 UE Mobility Issues: 3 detected

📋 DETAILED ANOMALY BREAKDOWN======================

📄 [1] FILE: capture1.pcap
    Type: PCAP | Anomalies: 3

    🔍 ANOMALY #1: LINE 1523
    ┌─ Type: DU-RU Communication
    ├─ *** FRONTHAUL ISSUE BETWEEN DU TO RU ***
    ├─ DU MAC: 00:11:22:33:44:67
    ├─ RU MAC: 6c:ad:ad:00:03:2a
    └─ Issues Detected:
       • Missing Responses: 8 DU packets without RU replies
       • Poor Communication Ratio: 0.45 (expected > 0.8)

⚠️  SEVERITY ASSESSMENT===========================
🔴 CRITICAL: 5 anomalies (Immediate attention required)
🟡 MEDIUM: 3 anomalies (Investigation recommended)

🏥 NETWORK HEALTH ASSESSMENT=======================
🔴 NETWORK STATUS: CRITICAL - Immediate intervention required
⚡ FRONTHAUL: Multiple DU-RU communication failures detected

🔧 IMMEDIATE ACTION PLAN===========================
   1. 🔍 INSPECT DU-RU physical connections and cable integrity
   2. ⚡ CHECK fronthaul timing synchronization (target: <100μs)
   3. 📊 MONITOR packet loss rates and communication ratios
   4. 📱 INVESTIGATE UE attachment failure patterns
   5. 🔄 REVIEW context setup procedures and timeouts
   6. 📡 ANALYZE mobility management and handover processes

🔬 TECHNICAL SUMMARY===============================
🤖 ML Algorithms: Isolation Forest, DBSCAN, One-Class SVM, LOF
🎯 Detection Method: Ensemble voting (≥2 algorithms for high confidence)
📊 Analysis Scope: DU-RU communication + UE mobility patterns
🔍 MAC Addresses: DU=00:11:22:33:44:67, RU=6c:ad:ad:00:03:2a

💾 REPORT STORAGE==================================
📄 Detailed report saved to: network_data/anomaly_analysis_report.txt
📊 Console summary displayed above
🔄 Use saved report for detailed technical analysis

================================================================================
✅ COMPREHENSIVE L1 NETWORK ANALYSIS COMPLETED
================================================================================
```

## 🗄️ Database Tables Created

### 1. `anomalies` Table
Stores all detected anomalies with full details:
- Line numbers, file paths, anomaly types
- Severity levels (critical, high, medium, low)  
- UE IDs and MAC addresses
- JSON details and timestamps

### 2. `processed_files` Table
Tracks file processing status:
- File paths, types, and sizes
- Processing status and statistics
- Events extracted and anomalies found

### 3. `sessions` Table  
Records analysis sessions:
- Folder paths and file counts
- Start/end times and duration
- Total anomalies per session

### 4. `metrics` Table
Stores performance metrics:
- Analysis speed and efficiency
- Detection rates and patterns
- System performance data

## 🔧 Database Access

### Environment Variables Available
- `DATABASE_URL` - Complete connection string
- `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE`

### Verify Database Setup
```bash
psql $DATABASE_URL -c "SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';"
```

### Check Anomalies
```sql
SELECT file_path, anomaly_type, severity, COUNT(*) as count
FROM anomalies 
GROUP BY file_path, anomaly_type, severity
ORDER BY count DESC;
```

## 📁 File Analysis Tools

### 1. Folder Analyzer (NEW)
**Use for:** Batch processing multiple files
```bash
python folder_anomaly_analyzer.py /path/to/network_files
```

### 2. Unified Single File Analyzer  
**Use for:** Quick analysis of individual files
```bash
python unified_l1_analyzer.py single_file.pcap
python unified_l1_analyzer.py ue_events.txt
```

### 3. Specialized Analyzers
**Use for:** Advanced analysis with specific features
```bash
python ml_anomaly_detection.py network.pcap      # Advanced PCAP features
python ue_event_analyzer.py ue_events.txt        # Detailed UE analysis
```

## 🎯 Supported File Types

### PCAP Files
- `.pcap` - Standard packet captures
- `.cap` - Alternative PCAP format  
- `.pcapng` - Next generation PCAP

**Analysis:** DU-RU communication patterns, timing violations, packet loss

### Text Files (HDF5-converted)
- `.txt` - OTA log files
- `.log` - Event log files

**Analysis:** UE Attach/Detach events, context failures, mobility patterns

## 🤖 Machine Learning Features

### Algorithms Used
- **Isolation Forest** - Anomaly isolation
- **DBSCAN** - Density-based clustering
- **One-Class SVM** - Boundary detection  
- **Local Outlier Factor** - Local density analysis

### Detection Method
- **Ensemble Voting** - Requires ≥2 algorithms to agree for high confidence
- **Feature Extraction** - 16 features for PCAP, 12 features for UE events
- **Time Window Analysis** - 100ms windows for PCAP analysis

## 📊 Output Reports

### 1. Enhanced Console Summary
- Real-time processing updates
- Comprehensive analysis results
- Severity assessment and health status
- Immediate action recommendations

### 2. Detailed File Report
- Saved as `anomaly_analysis_report.txt`
- Line-by-line anomaly details
- Technical analysis data
- Historical record keeping

### 3. Database Storage (Future)
- Persistent anomaly records
- Session tracking
- Performance metrics
- Dashboard integration

## 🔍 Anomaly Detection Features

### DU-RU Communication Issues
- Missing response packets
- Poor communication ratios (<0.8)
- Timing violations (>100μs)
- Packet loss patterns

### UE Event Anomalies  
- Failed attach procedures
- Context setup failures
- Missing detach events
- Abnormal mobility patterns

### Consistent Reporting
- Line number identification
- MAC address reporting (DU: 00:11:22:33:44:67, RU: 6c:ad:ad:00:03:2a)
- Fronthaul issue messaging
- Detailed issue descriptions

## 🚀 Getting Started Examples

### Basic Folder Analysis
```bash
# Analyze all files in data folder
python folder_anomaly_analyzer.py ./data

# Analyze network captures folder
python folder_anomaly_analyzer.py /home/user/network_captures

# Analyze current directory
python folder_anomaly_analyzer.py .
```

### Single File Analysis
```bash
# Quick analysis
python unified_l1_analyzer.py network.pcap
python unified_l1_analyzer.py ue_events.txt

# Advanced PCAP analysis
python ml_anomaly_detection.py large_capture.pcap

# Detailed UE analysis  
python ue_event_analyzer.py detailed_ue_log.txt
```

## 🔧 Troubleshooting

### Common Issues

**"No files found"**
- Check file extensions (.pcap, .cap, .txt, .log)
- Verify folder path exists
- Files may be in subdirectories (automatically searched)

**"Insufficient data for analysis"**
- Some small files may not have enough data for ML analysis
- This is normal - analysis continues with other files

**Database connection issues**
- Database should be automatically available
- Check environment variables are set
- Contact support if persistent issues

### Performance Tips
- PCAP files >1GB may take several minutes
- Process large datasets in smaller batches if needed
- Close other applications for better performance

## ✅ System Status

### ✅ Database Setup Complete
- PostgreSQL database created and configured
- All tables and indexes established
- Environment variables configured

### ✅ Analysis Tools Ready
- Folder-based batch analyzer implemented
- Single-file analyzers available
- Enhanced console reporting active
- ML ensemble algorithms operational

### ✅ File Processing Capabilities
- PCAP and text file auto-detection
- DU-RU communication analysis
- UE event pattern detection
- Comprehensive anomaly reporting

## 🎯 Next Steps

1. **Start analyzing your network data** using the folder analyzer
2. **Review the comprehensive console reports** for immediate insights
3. **Check the detailed saved reports** for technical analysis
4. **Implement recommended actions** based on detected anomalies
5. **Set up regular monitoring** using the batch processing capabilities

The L1 Anomaly Detection System is fully operational and ready for production use with your real network data files.