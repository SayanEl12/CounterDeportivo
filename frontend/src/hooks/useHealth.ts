import { useEffect, useState } from "react";
import { healthApi } from "../services/healthApi";
import type { Health } from "../types";

export function useHealth() {
  const [data, setData] = useState<Health | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    healthApi.get().then(setData).catch((e: Error) => setError(e.message));
  }, []);

  return { data, error, loading: !data && !error };
}