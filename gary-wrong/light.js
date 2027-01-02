/* 早上的太阳：暖主光有影子，天空和草地的反光补暗部 */
import * as T from 'three';
export function sun(r,s){r.outputColorSpace=T.SRGBColorSpace;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.0;
 const e=new T.Scene(),box=(x,y,z,w,h,d,c,i)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);e.add(m)};box(0,0,0,20,20,20,0x9cc4e4,.75);box(0,9.5,0,18,.1,18,0xbfe0ff,1.5);box(-7,8,6,5,.1,5,0xfff0cc,9);box(0,-9.5,0,19,.1,19,0x6c9a48,.75);box(9,3,2,.1,6,9,0xffe2c0,1.1);
 const g=new T.PMREMGenerator(r);s.environment=g.fromScene(e,.035).texture;g.dispose();
 const k=new T.DirectionalLight(0xffecc8,3.1);k.position.set(-7,12,9);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0005;k.shadow.normalBias=.03;k.shadow.radius=4;Object.assign(k.shadow.camera,{left:-8,right:8,top:9,bottom:-8,near:1,far:40});k.target.position.set(0,0,1);s.add(k,k.target);
 const h=new T.HemisphereLight(0xcfe6ff,0x8a9a5a,.75);s.add(h);return{key:k,hemi:h}}
