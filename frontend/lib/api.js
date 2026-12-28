import {notFound} from "next/navigation";
export const API=process.env.NEXT_PUBLIC_API_URL;
export async function get(path){
  const base=(typeof window==="undefined"&&process.env.API_INTERNAL_URL)||API;
  const r=await fetch(base+path,{cache:"no-store"});
  if(r.status===404) notFound();
  if(!r.ok) throw new Error("API "+r.status);
  return JSON.parse((await r.text()).replaceAll(base,API));
}
export const tgl=d=>new Date(d).toLocaleString("id-ID",{dateStyle:"long",timeStyle:"short",timeZone:"Asia/Jakarta"});
