import {get} from "../../lib/api";
import {Kartu} from "../../lib/ui";
export const metadata={title:"Program",description:"Program unggulan sekolah."};
export default async function L(){return <><h1>Program</h1><Kartu items={await get("/api/layanan/")} dasar="layanan"/></>}
