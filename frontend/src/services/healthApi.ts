import { http } from "./http";
import type { Health } from "../types";

export const healthApi = {
  get: () => http<Health>("/health"),
};