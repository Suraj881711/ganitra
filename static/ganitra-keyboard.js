/* Ganitra Smart Maths Keyboard: shared main-chat and Group-Study composer */
(function () {
  "use strict";
  const PHASES = [
    {name:"Basic Maths",cats:{
      Arithmetic:["+","−","×","÷","=","≠","≈","≡","<",">","≤","≥","±","∓","%","‰","!","√","∛","∜","∞","π","e","i","(",")","[","]","{","}","|","‖",":","∴","∵"],
      "Numbers & powers":["⁰","¹","²","³","⁴","⁵","⁶","⁷","⁸","⁹","₀","₁","₂","₃","₄","₅","₆","₇","₈","₉","⁺","⁻","⁼","⁽","⁾","₊","₋","₌","₍","₎","ⁿ","ₙ","½","⅓","⅔","¼","¾","⅕","⅖","⅗","⅘","⅙","⅚","⅛","⅜","⅝","⅞"],
      "Comparison & proportion":["<",">","≤","≥","≪","≫","≦","≧","≠","≈","≃","≅","≇","≉","∝","∼","≍","≐","≑","≒","≓","≔","≕","≖","≗","≙","≚","≜","≝","≞","≟","∶","∷"]
    }},
    {name:"Algebra",cats:{
      Algebra:["x","y","z","a","b","c","m","n","p","q","f(x)","g(x)","x²","x³","xⁿ","a²","b²","√x","|x|","(a+b)","(a−b)","a/b","Δ","∝","∴","∵"],
      "Fractions & roots":["⅟","½","⅓","⅔","¼","¾","⅕","⅖","⅗","⅘","⅙","⅚","⅛","⅜","⅝","⅞","√","∛","∜","ⁿ√","x/y","a/b","(x)/(y)","∞"],
      "Subscripts & superscripts":["⁰","¹","²","³","⁴","⁵","⁶","⁷","⁸","⁹","⁺","⁻","ⁿ","ⁱ","₀","₁","₂","₃","₄","₅","₆","₇","₈","₉","₊","₋","ₙ","ₓ","ᵢ","ⱼ","ₐ","ᵦ"]
    }},
    {name:"Calculus",cats:{
      Calculus:["∫","∬","∭","∮","∯","∰","∂","∇","Δ","d","dx","dy","dz","dt","∂x","∂y","∂²","lim","→","∞","∑","∏","sup","inf","max","min"],
      "Derivatives & limits":["f′","f″","f‴","dy/dx","d²y/dx²","∂y/∂x","∂²f","lim","x→0","x→∞","h→0","∇f","∇²","∂/∂x","d/dx","d/dt","′","″","‴","⁽ⁿ⁾"],
      "Integrals & series":["∫","∬","∭","∮","∯","∰","∫ₐᵇ","∑","∏","∐","⋃","⋂","Σ","Π","aₙ","∑ₙ","∑ᵢ₌₁ⁿ","∞","dx","dy","dz","dt"]
    }},
    {name:"Geometry",cats:{
      Geometry:["∠","∡","∢","°","′","″","⊥","∥","∦","△","▽","□","◇","○","◎","◯","⌒","⌢","⊙","⊚","⊛","∟","≅","∼","∝"],
      "Trigonometry":["sin","cos","tan","cot","sec","cosec","asin","acos","atan","sinh","cosh","tanh","sin⁻¹","cos⁻¹","tan⁻¹","θ","α","β","γ","π","°"],
      "Vectors & coordinates":["→","←","↔","↑","↓","↗","↘","↙","↖","⃗","‖v‖","|v|","·","×","⊥","∥","î","ĵ","k̂","(x,y)","(x,y,z)","O","r⃗"]
    }},
    {name:"Advanced",cats:{
      "Greek lowercase":["α","β","γ","δ","ε","ϵ","ζ","η","θ","ϑ","ι","κ","λ","μ","ν","ξ","ο","π","ϖ","ρ","ϱ","σ","ς","τ","υ","φ","ϕ","χ","ψ","ω"],
      "Greek uppercase":["Α","Β","Γ","Δ","Ε","Ζ","Η","Θ","Ι","Κ","Λ","Μ","Ν","Ξ","Ο","Π","Ρ","Σ","Τ","Υ","Φ","Χ","Ψ","Ω"],
      "Sets & logic":["∈","∉","∋","∌","⊂","⊃","⊆","⊇","⊄","⊅","⊈","⊉","∪","∩","∅","ℕ","ℤ","ℚ","ℝ","ℂ","∀","∃","∄","∧","∨","¬","⇒","⇔","∴","∵","⊤","⊥"],
      "Matrices & linear algebra":["[ ]","( )","| |","‖ ‖","⋅","×","⊗","⊕","det","tr","rank","dim","ker","im","λ","I","A⁻¹","Aᵀ","Aᴴ","Σ","diag","⟨","⟩"],
      "Statistics & probability":["μ","σ","σ²","s","s²","x̄","ȳ","P(A)","P(A|B)","E(X)","Var(X)","Cov(X,Y)","∑","√","n!","N","∼","≈","∝","⊥","∩","∪"],
      "Arrows & operators":["→","←","↔","⇒","⇐","⇔","↦","↪","↗","↘","↙","↖","↑","↓","↕","⟶","⟵","⟷","⊕","⊖","⊗","⊘","⊙","⋆","∘","∧","∨","∩","∪"]
    }}
  ];
  const EMOJI = "😀 😃 😄 😁 😆 😂 🤣 😊 😍 🥰 😎 🤔 😮 😢 😭 🙏 👏 👍 👎 ❤️ 💜 💙 💚 🔥 🎉 💯 📚 ✏️ 🧮 🌟 ✅ ❌ 🏆 👋 🙂 😉 😅 🥳 🤓 🫡".split(" ");
  const RECENT_KEY = "ganitra.maths.recent.v1", FAV_KEY = "ganitra.maths.favorites.v1";
  function read(key){try{return JSON.parse(localStorage.getItem(key)||"[]")}catch(_){return []}}
  function write(key,val){try{localStorage.setItem(key,JSON.stringify(val.slice(0,80)))}catch(_){}}
  function insert(target,value){
    if(!target)return;
    const s=Number.isInteger(target.selectionStart)?target.selectionStart:target.value.length;
    const e=Number.isInteger(target.selectionEnd)?target.selectionEnd:s;
    target.setRangeText(value,s,e,"end");target.focus();
    target.dispatchEvent(new Event("input",{bubbles:true}));
  }
  function make(tag,cls,txt){const e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}
  function init(root){
    const target=document.querySelector(root.dataset.gkTarget);if(!target)return;
    const wrap=make("div","gk-wrap"),toolbar=make("div","gk-toolbar");
    const maths=make("button","gk-trigger","∑ Maths"),emoji=make("button","gk-emoji-trigger","☺ Emoji");
    maths.type=emoji.type="button";maths.setAttribute("aria-expanded","false");
    const panel=make("section","gk-panel");panel.hidden=true;panel.setAttribute("aria-label","Ganitra Maths Keyboard");
    const top=make("div","gk-top"),search=make("input","gk-search"),close=make("button","gk-close","Close ×");
    search.type="search";search.placeholder="Search symbols: integral, alpha, subset…";search.setAttribute("aria-label","Search maths symbols");close.type="button";
    top.append(search,close);
    const phases=make("div","gk-phases"),cats=make("div","gk-cats"),grid=make("div","gk-grid"),templates=make("div","gk-templates"),tools=make("div","gk-tools"),bottom=make("div","gk-bottom"),note=make("p","gk-note","Tap a symbol to insert at the cursor. Search covers all five phases.");
    panel.append(top,phases,cats,grid,templates,tools,bottom,note);
    const emojiPanel=make("div","gk-emoji-panel");emojiPanel.hidden=true;
    EMOJI.forEach(x=>{const b=make("button","",x);b.type="button";b.addEventListener("click",()=>insert(target,x));emojiPanel.append(b)});
    toolbar.append(maths,emoji);wrap.append(toolbar,panel,emojiPanel);root.append(wrap);
    let phaseIndex=0,catName=Object.keys(PHASES[0].cats)[0];
    const symbols=[];PHASES.forEach(p=>Object.entries(p.cats).forEach(([cat,vals])=>vals.forEach(v=>symbols.push({v,phase:p.name,cat}))));
    function keyButton(v){const b=make("button","gk-key",v);b.type="button";b.title="Insert "+v;b.addEventListener("click",()=>{insert(target,v);const r=read(RECENT_KEY).filter(x=>x!==v);r.unshift(v);write(RECENT_KEY,r)});return b}
    function render(list){grid.replaceChildren();const seen=new Set();list.forEach(x=>{if(!seen.has(x.v)){seen.add(x.v);grid.append(keyButton(x.v))}});if(!seen.size)grid.append(make("p","gk-note","No matching symbols. Try another search."))}
    function renderPhase(){
      phases.replaceChildren();PHASES.forEach((p,i)=>{const b=make("button","gk-phase",String(i+1)+". "+p.name);b.type="button";b.setAttribute("aria-pressed",String(i===phaseIndex));b.addEventListener("click",()=>{phaseIndex=i;catName=Object.keys(PHASES[i].cats)[0];search.value="";renderPhase()});phases.append(b)});
      cats.replaceChildren();Object.keys(PHASES[phaseIndex].cats).forEach(c=>{const b=make("button","gk-cat",c);b.type="button";b.setAttribute("aria-pressed",String(c===catName));b.addEventListener("click",()=>{catName=c;renderPhase()});cats.append(b)});
      render(PHASES[phaseIndex].cats[catName].map(v=>({v})));
    }
    function names(v){const n={"∫":"integral","∑":"summation sigma","∏":"product pi","√":"square root","∛":"cube root","∞":"infinity","∂":"partial derivative","∇":"nabla gradient","π":"pi","θ":"theta","α":"alpha","β":"beta","γ":"gamma","Δ":"delta","∈":"element of","∉":"not element","⊂":"subset","⊆":"subset equal","∪":"union","∩":"intersection","∀":"for all","∃":"there exists","≤":"less equal","≥":"greater equal","≠":"not equal","≈":"approximately","→":"arrow","∮":"contour integral","σ":"sigma","μ":"mu","λ":"lambda"};return n[v]||""}
    search.addEventListener("input",()=>{const q=search.value.trim().toLowerCase();if(!q){renderPhase();return}phases.replaceChildren();cats.replaceChildren();render(symbols.filter(x=>(x.v+" "+x.phase+" "+x.cat+" "+names(x.v)).toLowerCase().includes(q)))});
    const recent=make("button","gk-util","★ Recent"),favs=make("button","gk-util","☆ Favorites"),back=make("button","gk-util","⌫ Backspace"),space=make("button","gk-util","Space"),enter=make("button","gk-util","↵ New line");
    [recent,favs,back,space,enter].forEach(b=>{b.type="button";bottom.append(b)});
    recent.addEventListener("click",()=>{search.value="";phases.replaceChildren();cats.replaceChildren();render(read(RECENT_KEY).map(v=>({v})))});
    favs.addEventListener("click",()=>{search.value="";phases.replaceChildren();cats.replaceChildren();render(read(FAV_KEY).map(v=>({v})))});
    const save=make("button","gk-util","☆ Save last symbol");save.type="button";save.addEventListener("click",()=>{const v=read(RECENT_KEY)[0];if(v){const f=read(FAV_KEY).filter(x=>x!==v);f.unshift(v);write(FAV_KEY,f);save.textContent="★ Saved "+v}});tools.append(save);
    back.addEventListener("click",()=>{const s=target.selectionStart||0,e=target.selectionEnd||s;if(s===e&&s>0)target.setRangeText("",s-1,e,"end");else target.setRangeText("",s,e,"end");target.focus();target.dispatchEvent(new Event("input",{bubbles:true}))});
    space.addEventListener("click",()=>insert(target," "));enter.addEventListener("click",()=>insert(target,"\n"));
    const formulas=[["Fraction","\\frac{a}{b}"],["Square root","\\sqrt{}"],["Integral","\\int_{}^{}"],["Summation","\\sum_{i=1}^{n}"],["Limit","\\lim_{x\\to a}"],["Matrix","\\begin{bmatrix}a&b\\\\c&d\\end{bmatrix}"],["Power","x^{n}"],["Subscript","x_{n}"],["Derivative","\\frac{dy}{dx}"]];
    formulas.forEach(([label,value])=>{const b=make("button","",label);b.type="button";b.addEventListener("click",()=>insert(target,value));templates.append(b)});
    maths.addEventListener("click",()=>{panel.hidden=!panel.hidden;emojiPanel.hidden=true;maths.setAttribute("aria-expanded",String(!panel.hidden));if(!panel.hidden){search.value="";renderPhase();search.focus({preventScroll:true})}});
    emoji.addEventListener("click",()=>{emojiPanel.hidden=!emojiPanel.hidden;panel.hidden=true;maths.setAttribute("aria-expanded","false")});
    close.addEventListener("click",()=>{panel.hidden=true;maths.setAttribute("aria-expanded","false")});
    document.addEventListener("keydown",ev=>{if(ev.key==="Escape"){panel.hidden=true;emojiPanel.hidden=true;maths.setAttribute("aria-expanded","false")}});
    renderPhase();
  }
  document.addEventListener("DOMContentLoaded",()=>document.querySelectorAll("[data-ganitra-keyboard]").forEach(init));
})();
