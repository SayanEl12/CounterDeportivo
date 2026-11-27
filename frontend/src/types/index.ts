export interface Tipo {
  id: string;
  nombre: string;
}

export interface Entrenamiento {
  id: string;
  fecha: string;      // "2026-11-27"
  hora: string;       // "06:00:00"
  tipo_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface Meta {
  id: string;
  fecha_inicio: string;
  fecha_fin: string;
  tipo_id: string;
  cantidad: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface Health {
  status: string;
  database: string;
}