/* 开发用：把不同动作排成一排看 */
import * as T from 'three';import {Gary,BASE} from '../gary.js';import {cl} from '../kit.js';import {envLight} from '../light.js';
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(innerWidth,innerHeight);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;document.body.append(r.domElement);
const s=new T.Scene();s.background=new T.Color(0xd9b48c);envLight(r,s);const f=new T.Mesh(new T.PlaneGeometry(40,40),new T.MeshStandardMaterial({color:0xc08a5a,roughness:.9}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;s.add(f);
const c=new T.PerspectiveCamera(22,innerWidth/innerHeight,.1,60);window.T=T;window.L={r,s,c,Gary,BASE,G:[],
 row(list,{gap=1.15,d=9,y=.8}={}){for(const g of this.G)s.remove(g.root);this.G=list.map((p,i)=>{const g=new Gary(s,{thief:p.thief});Object.assign(g.P,p);g.P.x=(i-(list.length-1)/2)*gap+(p.x||0);g.apply();return g});c.position.set(0,1.5,d);c.lookAt(0,y,0);r.render(s,c);r.render(s,c)}};window.ok=1;
