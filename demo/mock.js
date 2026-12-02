(function(){
  // Demo only: stands in for the claude.ai artifact runtime (window.claude.use("db")) with an
  // in-memory store, so the board runs from a plain file. Nothing is saved between visits.
  if (window.__PB_TODAY__) {
    const RealDate = Date, t0 = RealDate.now(), fixed = new RealDate(window.__PB_TODAY__ + "T10:00:00").getTime();
    const now = () => fixed + (RealDate.now() - t0);
    window.Date = class extends RealDate { constructor(...a) { if (a.length) super(...a); else super(now()); } static now() { return now(); } };
  }
  const D = window.__PB_DATA__;
  const store = { cards: new Map(Object.entries(D.cards)), plans: new Map(Object.entries(D.plans)),
    docs: new Map([["settings/board", D.settings], ["calendar/mirror", D.mirror]]) };
  const colL = {cards:[], plans:[]}, docL = {};
  const snapCol = n => ({docs:[...store[n].entries()].map(([id,d])=>({id, data:()=>JSON.parse(JSON.stringify(d))}))});
  const snapDoc = p => ({exists: store.docs.has(p), data:()=>JSON.parse(JSON.stringify(store.docs.get(p)||{}))});
  const emitCol = n => setTimeout(()=>colL[n].forEach(f=>f(snapCol(n))), 30);
  const emitDoc = p => setTimeout(()=>(docL[p]||[]).forEach(f=>f(snapDoc(p))), 30);
  function doc(path){
    const [col,id] = path.split("/");
    const isCol = col in colL && id;
    return {
      onSnapshot(cb){ (docL[path]=docL[path]||[]).push(cb); setTimeout(()=>cb(snapDoc(path)),20); return ()=>{}; },
      async set(d){ if(isCol){ store[col].set(id, d); emitCol(col);} else { store.docs.set(path, d); emitDoc(path);} },
      async update(p){ if(isCol){ store[col].set(id, Object.assign({}, store[col].get(id), p)); emitCol(col);} else { store.docs.set(path, Object.assign({}, store.docs.get(path), p)); emitDoc(path);} },
      async delete(){ if(isCol){ store[col].delete(id); emitCol(col);} else { store.docs.delete(path); emitDoc(path);} }
    };
  }
  const db = {
    collection(n){ return { onSnapshot(cb){ colL[n].push(cb); setTimeout(()=>cb(snapCol(n)),20); return ()=>{}; }, doc(id){ return doc(n+"/"+id); } }; },
    doc
  };
  window.claude = { use: async k => k==="db" ? db : null };
})();
