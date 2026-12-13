import { SignJWT, jwtVerify } from "jose"; import { cookies } from "next/headers"; import { NextRequest } from "next/server";
const secret=()=>new TextEncoder().encode(process.env.AUTH_SECRET||"unsafe-local-development-secret-change-me");
export async function issueSession(email:string){return new SignJWT({email,role:"buyer"}).setProtectedHeader({alg:"HS256"}).setIssuedAt().setExpirationTime("8h").sign(secret())}
export async function getUser(req?:NextRequest){try{const token=req?.cookies.get("pd_session")?.value||(await cookies()).get("pd_session")?.value;if(!token)return null;return (await jwtVerify(token,secret())).payload as {email:string;role:string}}catch{return null}}
