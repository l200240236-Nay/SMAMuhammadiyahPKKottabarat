import {get,tgl} from "../../../lib/api";
import {Kartu} from "../../../lib/ui";
const ambil=async p=>get(`/api/berita/${(await p).slug}/`);
export async function generateMetadata({params}){const x=await ambil(params);return {title:x.judul,description:x.ringkasan}}
export default async function D({params}){
  const x=await ambil(params); const d=await get("/api/berita/");
  return <><article><h1>{x.judul}</h1><p>{tgl(x.tanggal_terbit)}</p>{x.sampul&&<img src={x.sampul} alt=""/>}<p style={{whiteSpace:"pre-line"}}>{x.isi}</p></article>
    <h2>Berita lainnya</h2><Kartu items={d.results.filter(b=>b.id!==x.id).slice(0,3)} dasar="berita"/></>;
}
