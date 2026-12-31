"""跑酷手感：镜头退后、抬高一点，前面看得更远。"""
def view(s,rp):
    s=rp(s,"cy=(ready?1.9:3.6)+gz","cy=(ready?1.9:4.5)+gz")
    s=rp(s,"cz=(ready?5.4:6.0)+gz*.85","cz=(ready?5.4:7.7)+gz*.85")
    s=rp(s,"ready?.62:1.2-camS*.25","ready?.62:1.05-camS*.25")
    s=rp(s,"ready?0:-7-fk*5)","ready?0:-8.5-fk*5)")
    # 路面一律偏冷、偏灰：橘子、草莓这些障碍物才跳得出来
    s=rp(s,"let ZONE='home',lastZ='';const roadT=new T.Color(0x8d8a87);","let ZONE='home',lastZ='';const roadT=new T.Color(0x8d8a87),rdH={},rdC=c=>{const h={};c.getHSL(h);return c.setHSL(h.s>.12?h.h*.35+.6*.65:.6,Math.min(.1,h.s*.3+.03),Math.min(.56,Math.max(.36,h.l*.92)))};")
    n=s.count("roadM.material.color.setHex(TH.road)");assert n==1
    s=s.replace("roadM.material.color.setHex(TH.road)","rdC(roadM.material.color.setHex(TH.road))")
    import re
    s,k=re.subn(r"roadT\.setHex\(((?:[^()]|\([^()]*\))*)\)",r"rdC(roadT.setHex(\1))",s);assert k>=2,k
    s=rp(s,"scene.fog=new T.Fog(HZ,50,118);","scene.fog=new T.Fog(HZ,72,124);")
    # 跑的时候画面上少跳字：成就先收着，跑完再显示
    s=rp(s,"function acShow(){if(acB||!acQ.length||paused)return;","setInterval(()=>{if(acQ.length)acShow()},900);function acShow(){if(acB||!acQ.length||paused||st==='run')return;")
    # 高的房子、路灯、大树不投影到路上：路面干净，手机也省一半力气
    s=rp(s,"add=(m,dz)=>{if(!m)return;bk(m);m.position.z=sl.z+dz;","add=(m,dz)=>{if(!m)return;bk(m);for(const o of m.children)if(o.isMesh&&o.castShadow){const g=o.geometry;if(!g.boundingBox)g.computeBoundingBox();if((g.boundingBox.max.y+o.position.y)*m.scale.y>2.6)o.castShadow=false}m.position.z=sl.z+dz;")
    # 合并零件：直接算好写进去，不再一直开新资料，跑的时候才不会顿一下
    i=s.index("    const ge=ge0.index?ge0.toNonIndexed():ge0.clone();mt.multiplyMatrices(inv,o.matrixWorld);");j=s.index("  for(const o of gone)o.parent&&o.parent.remove(o);",i)
    s=s[:i]+"""    const I=ge0.index?ge0.index.array:null,n=I?I.length:ge0.attributes.position.count;let e=B.get(key);if(!e){e={m:vc?VCM[m.side]||(VCM[m.side]=new T.MeshStandardMaterial({vertexColors:true,roughness:.85,metalness:0,side:m.side})):m,L:[],N:0,vc,c:o.castShadow,r:o.receiveShadow};B.set(key,e)}e.L.push([o,ge0,I,n,m.color]);e.N+=n;gone.push(o)});
"""+s[j:]
    i=s.index("  for(const e of B.values()){const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(e.p,3))",i);j=s.index("const me=new T.Mesh(ge,e.m)",i)
    s=s[:i]+"""  for(const e of B.values()){const P=new Float32Array(e.N*3),Q=new Float32Array(e.N*3),U=new Float32Array(e.N*2),K=e.vc?new Float32Array(e.N*3):null;let w=0;for(const[o,g0,I,n,c]of e.L){mt.multiplyMatrices(inv,o.matrixWorld);nm.getNormalMatrix(mt);const a=mt.elements,b=nm.elements,pa=g0.attributes.position,na=g0.attributes.normal,ua=g0.attributes.uv,pr=!pa.isInterleavedBufferAttribute&&!pa.normalized?pa.array:null,nr=!na.isInterleavedBufferAttribute&&!na.normalized?na.array:null,fl=mt.determinant()<0;for(let i=0;i<n;i++){let k=i;if(fl){const r=i%3;if(r)k=i+(r===1?1:-1)}if(I)k=I[k];const x=pr?pr[k*3]:pa.getX(k),y=pr?pr[k*3+1]:pa.getY(k),z=pr?pr[k*3+2]:pa.getZ(k),u=nr?nr[k*3]:na.getX(k),v=nr?nr[k*3+1]:na.getY(k),t=nr?nr[k*3+2]:na.getZ(k),j=w*3;P[j]=a[0]*x+a[4]*y+a[8]*z+a[12];P[j+1]=a[1]*x+a[5]*y+a[9]*z+a[13];P[j+2]=a[2]*x+a[6]*y+a[10]*z+a[14];const X=b[0]*u+b[3]*v+b[6]*t,Y=b[1]*u+b[4]*v+b[7]*t,Z=b[2]*u+b[5]*v+b[8]*t,l=1/(Math.sqrt(X*X+Y*Y+Z*Z)||1);Q[j]=X*l;Q[j+1]=Y*l;Q[j+2]=Z*l;if(ua){U[w*2]=ua.getX(k);U[w*2+1]=ua.getY(k)}if(K){K[j]=c.r;K[j+1]=c.g;K[j+2]=c.b}w++}}const ge=new T.BufferGeometry();ge.setAttribute('position',new T.BufferAttribute(P,3));ge.setAttribute('normal',new T.BufferAttribute(Q,3));ge.setAttribute('uv',new T.BufferAttribute(U,2));if(K)ge.setAttribute('color',new T.BufferAttribute(K,3));for(const[,g0]of e.L)g0.dispose();"""+s[j:]
    return s
