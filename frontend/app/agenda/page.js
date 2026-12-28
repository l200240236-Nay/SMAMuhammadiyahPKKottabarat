import {get} from "../../lib/api";
import {Acara} from "../../lib/ui";
export const metadata={title:"Agenda",description:"Agenda kegiatan sekolah."};
export default async function A(){
  const [a,s]=await Promise.all(["akan-datang","selesai"].map(w=>get(`/api/agenda/?waktu=${w}`)));
  return <><h1>Akan datang</h1><Acara items={a}/><h2>Sudah terlaksana</h2><Acara items={s}/></>;
}
