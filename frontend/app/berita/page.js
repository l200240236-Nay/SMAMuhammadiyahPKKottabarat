import Link from "next/link";
import {get} from "../../lib/api";
import {Kartu} from "../../lib/ui";
export const metadata={title:"Berita",description:"Kabar terbaru sekolah."};
export default async function B({searchParams}){
  const {page="1",q=""}=await searchParams;
  const d=await get(`/api/berita/?${new URLSearchParams({page,search:q})}`);
  const ke=n=>`/berita?${new URLSearchParams({page:n,q})}`;
  return <><h1>Berita</h1><form action="/berita"><input name="q" defaultValue={q} placeholder="Cari berita"/><button>Cari</button></form>
    <Kartu items={d.results} dasar="berita"/>
    <p>{d.previous&&<Link href={ke(+page-1)}>Sebelumnya</Link>} Halaman {page} {d.next&&<Link href={ke(+page+1)}>Berikutnya</Link>}</p></>;
}
