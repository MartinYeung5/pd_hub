import { NextResponse } from "next/server"; import { ZodError } from "zod";
export function fail(e:unknown){if(e instanceof ZodError)return NextResponse.json({error:"Invalid request",issues:e.flatten().fieldErrors},{status:400});console.error(e);return NextResponse.json({error:"Internal server error"},{status:500})}
