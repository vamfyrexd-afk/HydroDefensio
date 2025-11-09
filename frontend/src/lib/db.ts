import { openDB, DBSchema, IDBPDatabase } from 'idb';

interface ReportQueueItem {
  id?: number;
  data: any;
  timestamp: number;
  synced: boolean;
}

interface HydroDefensioDB extends DBSchema {
  reportQueue: {
    key: number;
    value: ReportQueueItem;
    indexes: { 'by-synced': boolean };
  };
}

let db: IDBPDatabase<HydroDefensioDB> | null = null;

export async function initDB() {
  if (db) return db;
  
  db = await openDB<HydroDefensioDB>('hydrodefensio', 1, {
    upgrade(db) {
      const store = db.createObjectStore('reportQueue', {
        keyPath: 'id',
        autoIncrement: true,
      });
      store.createIndex('by-synced', 'synced');
    },
  });
  
  return db;
}

export async function queueReport(data: any): Promise<number> {
  const db = await initDB();
  const item: ReportQueueItem = {
    data,
    timestamp: Date.now(),
    synced: false,
  };
  return await db.add('reportQueue', item);
}

export async function getQueuedReports(): Promise<ReportQueueItem[]> {
  const db = await initDB();
  const tx = db.transaction('reportQueue', 'readonly');
  const index = tx.store.index('by-synced');
  return await index.getAll(false);
}

export async function markReportSynced(id: number) {
  const db = await initDB();
  const item = await db.get('reportQueue', id);
  if (item) {
    item.synced = true;
    await db.put('reportQueue', item);
  }
}

export async function removeReport(id: number) {
  const db = await initDB();
  await db.delete('reportQueue', id);
}

export async function syncQueuedReports() {
  const queue = await getQueuedReports();
  const { reportsAPI } = await import('./api');
  
  for (const item of queue) {
    try {
      await reportsAPI.create(item.data);
      await markReportSynced(item.id!);
      await removeReport(item.id!);
    } catch (error) {
      console.error('Failed to sync report:', error);
    }
  }
}

// Listen for online event
if (typeof window !== 'undefined') {
  window.addEventListener('online', () => {
    syncQueuedReports();
  });
}

