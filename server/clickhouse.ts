import { createClient, ClickHouseClient } from '@clickhouse/client';

interface ClickHouseClientInstance {
  client: ClickHouseClient;
}

class ClickHouseDB {
  private client: ClickHouseClient;

  constructor() {
    // ClickHouse client configuration
    this.client = createClient({
      host: process.env.CLICKHOUSE_HOST || 'http://localhost:8123',
      username: process.env.CLICKHOUSE_USER || 'default',
      password: process.env.CLICKHOUSE_PASSWORD || '',
      database: process.env.CLICKHOUSE_DATABASE || 'l1_anomaly_detection',
    });
  }

  async query(sql: string, params: any[] = []) {
    try {
      const result = await this.client.query({
        query: sql,
        query_params: params,
      });
      return await result.json();
    } catch (error) {
      console.error('ClickHouse Query Error:', error);
      throw error;
    }
  }

  async insert(table: string, data: any[]) {
    try {
      await this.client.insert({
        table,
        values: data,
        format: 'JSONEachRow',
      });
    } catch (error) {
      console.error('ClickHouse Insert Error:', error);
      throw error;
    }
  }

  async command(sql: string) {
    try {
      await this.client.command({ query: sql });
    } catch (error) {
      console.error('ClickHouse Command Error:', error);
      throw error;
    }
  }

  getClient(): ClickHouseClient {
    return this.client;
  }
}

export const clickhouse = new ClickHouseDB();
export default clickhouse;