import {get} from "../../../lib/api";
const ambil=async p=>get(`/api/layanan/${(await p).slug}/`);
export async function generateMetadata({params}){const x=await ambil(params);return {title:x.nama,description:x.ringkasan}}
export default async function D({params}){const x=await ambil(params);return <article><h1>{x.nama}</h1>{x.gambar&&<img src={x.gambar} alt=""/>}<p style={{whiteSpace:"pre-line"}}>{x.deskripsi}</p></article>}
