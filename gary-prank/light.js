/* 灯光：一盏有影子的暖主灯，加柔和的环境反光 */
import * as T from 'three';
export function envLight(r,s){r.outputColorSpace=T.SRGBColorSpace;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=.92;
 const e=new T.Scene(),box=(x,y,z,w,h,d,c,i)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);e.add(m)};box(0,0,0,20,20,20,0x8a6f5c,.55);box(0,9,2,9,.1,7,0xffe6c0,5);box(-9,3,5,.1,6,6,0xbfd4ff,2);box(9,2,4,.1,5,5,0xffc79a,1.6);box(0,-9,0,18,.1,18,0x7a4a2c,.8);
 const g=new T.PMREMGenerator(r);s.environment=g.fromScene(e,.04).texture;g.dispose();
 const k=new T.DirectionalLight(0xfff0d8,2.3);k.position.set(-3.5,9,8);k.castShadow=true;k.shadow.mapSize.set(1024,1024);k.shadow.bias=-.0006;k.shadow.normalBias=.025;k.shadow.radius=5;Object.assign(k.shadow.camera,{left:-6,right:6,top:8,bottom:-4,near:1,far:30});s.add(k,k.target);
 const h=new T.HemisphereLight(0xfff2e2,0xa8724a,.55);s.add(h);return{key:k,hemi:h}}
