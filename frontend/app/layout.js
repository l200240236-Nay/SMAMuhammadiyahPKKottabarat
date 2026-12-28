import Link from "next/link";
import {get} from "../lib/api";
import "./globals.css";
export const dynamic="force-dynamic";
export const metadata={title:{default:"SMA Muhammadiyah PK Kottabarat",template:"%s | SMA Muh PK Kottabarat"},description:"SMA Muhammadiyah Program Khusus Kottabarat Surakarta: profil, program unggulan, berita, dan agenda."};
export default async function Layout({children}){
  const [p,t]=await Promise.all([get("/api/profil/"),get("/api/tautan/")]).catch(()=>[{},[]]);
  return <html lang="id"><body>
    <header><Link href="/" className="brand"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Muhammadiyah.svg" alt="Logo Muhammadiyah"/>{p.nama_singkat||"SMA Muh PK Kottabarat"}</Link>
      <nav>{["profil","layanan","berita","agenda","kontak"].map(m=><Link key={m} href={"/"+m}>{m[0].toUpperCase()+m.slice(1)}</Link>)}</nav></header>
    <main>{children}</main>
    <footer><p><b>{p.nama}</b><br/>{p.alamat}<br/>{p.telepon} {p.email}</p>
      <p>{t.map(x=><a key={x.id} href={x.url}>{x.nama} </a>)}</p>
      <p>Website ini dibuat untuk tugas kuliah Pemrograman Web berbasis Framework, bukan website resmi SMA Muhammadiyah PK Kottabarat.</p>
      <p>Logo Muhammadiyah: K. H. Siradj Dahlan, vektor oleh Hibensis, via Wikimedia Commons, lisensi CC BY-SA 4.0</p></footer>
  </body></html>;
}
