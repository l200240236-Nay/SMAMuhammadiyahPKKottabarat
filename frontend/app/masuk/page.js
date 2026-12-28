"use client";
import {useState} from "react";
import {useRouter} from "next/navigation";
import {API} from "../../lib/api";
export default function Masuk(){
  const [err,setErr]=useState(""),router=useRouter();
  async function login(e){
    e.preventDefault();
    try{
      const r=await fetch(API+"/api/auth/token/",{method:"POST",body:new FormData(e.target)});
      if(!r.ok) return setErr("Username atau password salah.");
      sessionStorage.setItem("token",(await r.json()).access); router.push("/kelola");
    }catch{setErr("Server tidak bisa dihubungi.")}
  }
  return <form onSubmit={login}><h1>Masuk</h1><input name="username" placeholder="Username" required/><input name="password" type="password" placeholder="Password" required/><button>Masuk</button><p className="err">{err}</p></form>;
}
