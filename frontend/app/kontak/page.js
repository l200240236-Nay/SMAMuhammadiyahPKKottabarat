import {get} from "../../lib/api";
import Form from "./form";
export const metadata={title:"Kontak",description:"Hubungi sekolah."};
export default async function K(){const p=await get("/api/profil/");return <><h1>Kontak</h1><p>{p.alamat}<br/>{p.telepon}<br/>{p.email}<br/>Jam layanan: {p.jam_layanan||"belum tersedia"}</p><Form/></>}
