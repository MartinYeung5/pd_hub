import { z } from "zod";
export const orderSchema=z.object({region:z.string().trim().min(2).max(80),ageBand:z.string().trim().min(2).max(30),category:z.string().trim().min(2).max(80),quantity:z.coerce.number().int().min(1).max(1000),minQuality:z.coerce.number().min(0).max(100)});
export const ratingSchema=z.object({orderId:z.string().min(1),score:z.coerce.number().int().min(1).max(5),comment:z.string().trim().max(1000).optional()});
