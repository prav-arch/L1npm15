#!/usr/bin/env python3
"""
ClickHouse Local Database Setup Script for L1 Troubleshooting System
Creates the necessary database schema and tables for anomaly detection
"""

import clickhouse_connect
import sys
import json
from datetime import datetime

def create_clickhouse_schema():
    """Create ClickHouse database and tables for L1 anomaly detection"""
    
    try:
        # Connect to ClickHouse (adjust host/port as needed for your local setup)
        client = clickhouse_connect.get_client(
            host='localhost',
            port=8123,
            username='default',
            password='',
        )
        
        print("🔗 Connected to ClickHouse successfully")
        
        # Create database
        client.command("CREATE DATABASE IF NOT EXISTS l1_anomaly_detection")
        print("✅ Database 'l1_anomaly_detection' created")
        
        # Use the database
        client = clickhouse_connect.get_client(
            host='localhost',
            port=8123,
            username='default',
            password='',
            database='l1_anomaly_detection'
        )
        
        # Create anomalies table with MergeTree engine for time-series optimization
        anomalies_schema = """
        CREATE TABLE IF NOT EXISTS anomalies (
            id UInt64,
            file_path String,
            file_type String,
            packet_number UInt32,
            anomaly_type String,
            severity Enum8('low' = 1, 'medium' = 2, 'high' = 3, 'critical' = 4),
            description String,
            details String,
            ue_id String,
            du_mac String,
            ru_mac String,
            timestamp DateTime DEFAULT now(),
            status Enum8('open' = 1, 'investigating' = 2, 'resolved' = 3, 'active' = 4)
        ) ENGINE = MergeTree()
        ORDER BY (timestamp, id)
        PARTITION BY toYYYYMM(timestamp)
        TTL timestamp + INTERVAL 1 YEAR
        """
        
        client.command(anomalies_schema)
        print("✅ Anomalies table created with MergeTree engine")
        
        # Create processed_files table
        files_schema = """
        CREATE TABLE IF NOT EXISTS processed_files (
            id UInt64,
            filename String,
            file_type String,
            file_size UInt64,
            upload_date DateTime DEFAULT now(),
            processing_status Enum8('pending' = 1, 'processing' = 2, 'completed' = 3, 'failed' = 4),
            anomalies_found UInt32 DEFAULT 0,
            processing_time UInt32,
            error_message String
        ) ENGINE = MergeTree()
        ORDER BY upload_date
        """
        
        client.command(files_schema)
        print("✅ Processed files table created")
        
        # Create sessions table
        sessions_schema = """
        CREATE TABLE IF NOT EXISTS sessions (
            id UInt64,
            session_id String,
            start_time DateTime,
            end_time DateTime,
            packets_analyzed UInt32 DEFAULT 0,
            anomalies_detected UInt32 DEFAULT 0,
            source_file String
        ) ENGINE = MergeTree()
        ORDER BY start_time
        """
        
        client.command(sessions_schema)
        print("✅ Sessions table created")
        
        # Create metrics table for dashboard
        metrics_schema = """
        CREATE TABLE IF NOT EXISTS metrics (
            id UInt64,
            metric_name String,
            metric_value Float64,
            timestamp DateTime DEFAULT now(),
            category String
        ) ENGINE = MergeTree()
        ORDER BY timestamp
        """
        
        client.command(metrics_schema)
        print("✅ Metrics table created")
        
        # Insert sample data to test the system
        print("\n📊 Inserting sample anomaly data...")
        
        sample_anomalies = [
            (
                1, '/test/sample.pcap', 'pcap', 150, 'DU-RU Communication', 'high',
                '*** FRONTHAUL ISSUE BETWEEN DU TO RU *** - DU-RU Communication',
                '{"missing_responses": 5, "communication_ratio": 0.65}',
                '', '00:11:22:33:44:67', '6c:ad:ad:00:03:2a',
                datetime.now(), 'active'
            ),
            (
                2, '/test/ue_events.txt', 'log', 75, 'UE Event Pattern', 'critical',
                '*** FRONTHAUL ISSUE BETWEEN DU TO RU *** - UE Event Pattern',
                '{"failed_attaches": 3, "context_failures": 2}',
                '460110123456789', '00:11:22:33:44:67', '6c:ad:ad:00:03:2a',
                datetime.now(), 'active'
            )
        ]
        
        client.insert('anomalies', sample_anomalies, column_names=[
            'id', 'file_path', 'file_type', 'packet_number', 'anomaly_type',
            'severity', 'description', 'details', 'ue_id', 'du_mac', 
            'ru_mac', 'timestamp', 'status'
        ])
        
        print("✅ Sample anomaly data inserted")
        
        # Test query
        result = client.query("SELECT count() FROM anomalies")
        count = result.result_rows[0][0] if result.result_rows else 0
        print(f"✅ Verification: {count} anomalies in database")
        
        print("\n🎉 ClickHouse setup completed successfully!")
        print("🔧 Database: l1_anomaly_detection")
        print("📋 Tables: anomalies, processed_files, sessions, metrics")
        print("💾 Engine: MergeTree with time-series optimization")
        print("\n🚀 Your system is ready to connect to ClickHouse database!")
        
        return True
        
    except Exception as e:
        print(f"❌ ClickHouse setup failed: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Ensure ClickHouse server is running: sudo systemctl status clickhouse-server")
        print("2. Check connection: curl http://localhost:8123/ping")
        print("3. Verify credentials and port (default: 8123)")
        return False

if __name__ == "__main__":
    print("🗄️  ClickHouse L1 Anomaly Detection Setup")
    print("=" * 50)
    
    if create_clickhouse_schema():
        sys.exit(0)
    else:
        sys.exit(1)