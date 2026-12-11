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
    const english=make("button","gk-trigger","ABC English"),maths=make("button","gk-trigger","∑ Maths"),emoji=make("button","gk-emoji-trigger","☺ Emoji"),handwriting=make("button","gk-emoji-trigger","✍ Write");
    english.type=maths.type=emoji.type=handwriting.type="button";maths.setAttribute("aria-expanded","false");english.setAttribute("aria-expanded","false");handwriting.setAttribute("aria-expanded","false");
    const panel=make("section","gk-panel");panel.hidden=true;panel.setAttribute("aria-label","Ganitra Maths Keyboard");
    const top=make("div","gk-top"),search=make("input","gk-search"),close=make("button","gk-close","Close ×");
    search.type="search";search.placeholder="Search symbols: integral, alpha, subset…";search.setAttribute("aria-label","Search maths symbols");close.type="button";
    top.append(search,close);
    const phases=make("div","gk-phases"),cats=make("div","gk-cats"),grid=make("div","gk-grid"),templates=make("div","gk-templates"),tools=make("div","gk-tools"),bottom=make("div","gk-bottom"),note=make("p","gk-note","Tap a symbol to insert at the cursor. Search covers all five phases.");
    const matrixBuilder=make("section","gk-matrix-builder");matrixBuilder.hidden=true;
    const matrixTitle=make("strong","","Build a matrix");
    const matrixControls=make("div","gk-matrix-controls");
    const matrixRows=make("select","gk-matrix-size"),matrixCols=make("select","gk-matrix-size");
    [2,3,4].forEach(n=>{const ro=make("option","",String(n));ro.value=String(n);matrixRows.append(ro);const co=make("option","",String(n));co.value=String(n);matrixCols.append(co)});
    matrixRows.setAttribute("aria-label","Matrix rows");matrixCols.setAttribute("aria-label","Matrix columns");
    const matrixGrid=make("div","gk-matrix-grid"),matrixInsert=make("button","gk-util","Insert matrix");
    matrixInsert.type="button";matrixControls.append(make("span","","Rows"),matrixRows,make("span","","Columns"),matrixCols,matrixInsert);
    matrixBuilder.append(matrixTitle,matrixControls,matrixGrid);
    panel.append(top,phases,cats,grid,templates,matrixBuilder,tools,bottom,note);
    const emojiPanel=make("div","gk-emoji-panel");emojiPanel.hidden=true;
    EMOJI.forEach(x=>{const b=make("button","",x);b.type="button";b.addEventListener("click",()=>insert(target,x));emojiPanel.append(b)});
    const handwritingPanel=make("section","gk-handwriting-panel");handwritingPanel.hidden=true;
    handwritingPanel.setAttribute("aria-label","Handwriting maths input");
    const handwritingHeading=make("div","gk-handwriting-heading","Write a maths question");
    const handwritingCanvas=make("canvas","gk-handwriting-canvas");
    handwritingCanvas.width=1000;handwritingCanvas.height=280;handwritingCanvas.tabIndex=0;
    handwritingCanvas.setAttribute("aria-label","Draw a maths question with your finger or mouse");
    const handwritingActions=make("div","gk-handwriting-actions");
    const clearHandwriting=make("button","gk-util","Clear");
    const recognizeHandwriting=make("button","gk-util","Recognize");
    const closeHandwriting=make("button","gk-util","Close");
    const handwritingStatus=make("p","gk-note","Draw clearly, then recognize. The result is inserted for you to review before solving.");handwritingStatus.setAttribute("role","status");
    [clearHandwriting,recognizeHandwriting,closeHandwriting].forEach(b=>{b.type="button";handwritingActions.append(b)});
    handwritingPanel.append(handwritingHeading,handwritingCanvas,handwritingActions,handwritingStatus);
    const handwritingContext=handwritingCanvas.getContext("2d");
    handwritingContext.fillStyle="#ffffff";handwritingContext.fillRect(0,0,handwritingCanvas.width,handwritingCanvas.height);
    handwritingContext.strokeStyle="#111827";handwritingContext.lineWidth=7;handwritingContext.lineCap="round";handwritingContext.lineJoin="round";
    let handwritingDrawing=false;
    function handwritingPoint(ev){const r=handwritingCanvas.getBoundingClientRect();return {x:(ev.clientX-r.left)*handwritingCanvas.width/r.width,y:(ev.clientY-r.top)*handwritingCanvas.height/r.height};}
    handwritingCanvas.addEventListener("pointerdown",ev=>{handwritingDrawing=true;handwritingCanvas.setPointerCapture(ev.pointerId);const p=handwritingPoint(ev);handwritingContext.beginPath();handwritingContext.moveTo(p.x,p.y);});
    handwritingCanvas.addEventListener("pointermove",ev=>{if(!handwritingDrawing)return;const p=handwritingPoint(ev);handwritingContext.lineTo(p.x,p.y);handwritingContext.stroke();});
    ["pointerup","pointercancel","lostpointercapture"].forEach(name=>handwritingCanvas.addEventListener(name,()=>{handwritingDrawing=false;}));
    clearHandwriting.addEventListener("click",()=>{handwritingContext.clearRect(0,0,handwritingCanvas.width,handwritingCanvas.height);handwritingContext.fillStyle="#ffffff";handwritingContext.fillRect(0,0,handwritingCanvas.width,handwritingCanvas.height);handwritingContext.strokeStyle="#111827";handwritingStatus.textContent="Canvas cleared. Write your question."});
    closeHandwriting.addEventListener("click",()=>{handwritingPanel.hidden=true;handwriting.setAttribute("aria-expanded","false")});
    recognizeHandwriting.addEventListener("click",async()=>{
      recognizeHandwriting.disabled=true;handwritingStatus.textContent="Recognizing handwriting…";
      try{
        const blob=await new Promise(resolve=>handwritingCanvas.toBlob(resolve,"image/png"));
        if(!blob)throw new Error("Canvas image could not be created");
        const form=new FormData();form.append("file",blob,"ganitra-handwriting.png");
        let response=await fetch("/photo-vision",{method:"POST",body:form,credentials:"same-origin"});
        let data=await response.json();
        let recognized=(data.prefill||data.text||"").trim();
        if(!response.ok||data.kind!=="text"||!recognized){
          response=await fetch("/photo-ocr",{method:"POST",body:form,credentials:"same-origin"});
          data=await response.json();recognized=(data.prefill||data.text||"").trim();
        }
        if(!response.ok||data.kind!=="text"||!recognized)throw new Error(data.message||data.code||"No readable maths found");
        insert(target,recognized);
        handwritingStatus.textContent="Text inserted. Review and correct it before solving.";
        handwritingContext.clearRect(0,0,handwritingCanvas.width,handwritingCanvas.height);handwritingContext.fillStyle="#ffffff";handwritingContext.fillRect(0,0,handwritingCanvas.width,handwritingCanvas.height);handwritingContext.strokeStyle="#111827";
        handwritingPanel.hidden=true;handwriting.setAttribute("aria-expanded","false");
      }catch(error){handwritingStatus.textContent="Could not recognize this writing. Try clearer writing or use the photo input. "+(error&&error.message?error.message:"");}
      finally{recognizeHandwriting.disabled=false;}
    });
    toolbar.append(english,maths,emoji,handwriting);wrap.append(toolbar,panel,emojiPanel,handwritingPanel);root.append(wrap);
    let phaseIndex=0,catName=Object.keys(PHASES[0].cats)[0],keyboardMode="math";
    const symbols=[];PHASES.forEach(p=>Object.entries(p.cats).forEach(([cat,vals])=>vals.forEach(v=>symbols.push({v,phase:p.name,cat}))));
    function keyButton(v){const b=make("button","gk-key",v);b.type="button";b.title="Insert "+v;b.addEventListener("click",()=>{insert(target,v);const r=read(RECENT_KEY).filter(x=>x!==v);r.unshift(v);write(RECENT_KEY,r)});return b}
    function render(list){grid.replaceChildren();const seen=new Set();list.forEach(x=>{if(!seen.has(x.v)){seen.add(x.v);grid.append(keyButton(x.v))}});if(!seen.size)grid.append(make("p","gk-note","No matching symbols. Try another search."))}
    function renderPhase(){
      grid.classList.remove("gk-english-grid");grid.style.gridTemplateColumns="";
      search.hidden=false;phases.hidden=false;cats.hidden=false;templates.hidden=false;tools.hidden=false;note.hidden=false;
      phases.replaceChildren();PHASES.forEach((p,i)=>{const b=make("button","gk-phase",String(i+1)+". "+p.name);b.type="button";b.setAttribute("aria-pressed",String(i===phaseIndex));b.addEventListener("click",()=>{phaseIndex=i;catName=Object.keys(PHASES[i].cats)[0];search.value="";renderPhase()});phases.append(b)});
      cats.replaceChildren();Object.keys(PHASES[phaseIndex].cats).forEach(c=>{const b=make("button","gk-cat",c);b.type="button";b.setAttribute("aria-pressed",String(c===catName));b.addEventListener("click",()=>{catName=c;renderPhase()});cats.append(b)});
      render(PHASES[phaseIndex].cats[catName].map(v=>({v})));
    }
    function names(v){const n={"∫":"integral","∑":"summation sigma","∏":"product pi","√":"square root","∛":"cube root","∞":"infinity","∂":"partial derivative","∇":"nabla gradient","π":"pi","θ":"theta","α":"alpha","β":"beta","γ":"gamma","Δ":"delta","∈":"element of","∉":"not element","⊂":"subset","⊆":"subset equal","∪":"union","∩":"intersection","∀":"for all","∃":"there exists","≤":"less equal","≥":"greater equal","≠":"not equal","≈":"approximately","→":"arrow","∮":"contour integral","σ":"sigma","μ":"mu","λ":"lambda"};return n[v]||""}
    const letterRows=["1234567890","qwertyuiop","asdfghjkl","zxcvbnm"];
    let shifted=false;
    function renderEnglish(){
      search.hidden=true;phases.hidden=true;cats.hidden=true;templates.hidden=true;matrixBuilder.hidden=true;tools.hidden=true;note.hidden=true;
      grid.replaceChildren();grid.classList.add("gk-english-grid");grid.style.gridTemplateColumns="";
      letterRows.forEach((row,index)=>{
        const line=make("div","gk-letter-row");
        if(index===2)line.style.paddingLeft="5%";
        if(index===3)line.style.paddingLeft="12%";
        [...row].forEach(ch=>{
          const val=shifted?ch.toUpperCase():ch;
          const b=keyButton(val);b.setAttribute("aria-label","Type "+val);line.append(b);
        });
        grid.append(line);
      });
      const controls=make("div","gk-letter-row gk-letter-controls");
      const shift=make("button","gk-key","⇧ Shift");shift.type="button";shift.setAttribute("aria-pressed",String(shifted));
      shift.addEventListener("click",()=>{shifted=!shifted;renderEnglish()});
      const dash=make("button","gk-key","-");dash.type="button";dash.addEventListener("click",()=>insert(target,"-"));
      const comma=make("button","gk-key",",");comma.type="button";comma.addEventListener("click",()=>insert(target,","));
      const period=make("button","gk-key",".");period.type="button";period.addEventListener("click",()=>insert(target,"."));
      const question=make("button","gk-key","?");question.type="button";question.addEventListener("click",()=>insert(target,"?"));
      const spaceKey=make("button","gk-key gk-space-key","Space");spaceKey.type="button";spaceKey.addEventListener("click",()=>insert(target," "));
      const backKey=make("button","gk-key","⌫");backKey.type="button";backKey.addEventListener("click",()=>{const s=target.selectionStart||0,e=target.selectionEnd||s;if(s===e&&s>0)target.setRangeText("",s-1,e,"end");else target.setRangeText("",s,e,"end");target.focus();target.dispatchEvent(new Event("input",{bubbles:true}))});
      const enterKey=make("button","gk-key","↵");enterKey.type="button";enterKey.addEventListener("click",()=>{if(target.tagName==="TEXTAREA")insert(target,"\n");else if(target.form&&typeof target.form.requestSubmit==="function")target.form.requestSubmit();});
      controls.append(shift,dash,comma,spaceKey,period,question,backKey,enterKey);grid.append(controls);
    }
    english.addEventListener("click",()=>{const shouldOpen=panel.hidden||keyboardMode!=="english";panel.hidden=!shouldOpen;emojiPanel.hidden=true;handwritingPanel.hidden=true;handwriting.setAttribute("aria-expanded","false");keyboardMode="english";maths.setAttribute("aria-expanded","false");english.setAttribute("aria-expanded",String(shouldOpen));if(shouldOpen){renderEnglish();target.focus({preventScroll:true})}});
    search.addEventListener("input",()=>{const q=search.value.trim().toLowerCase();if(!q){renderPhase();return}phases.replaceChildren();cats.replaceChildren();render(symbols.filter(x=>(x.v+" "+x.phase+" "+x.cat+" "+names(x.v)).toLowerCase().includes(q)))});
    const recent=make("button","gk-util","★ Recent"),favs=make("button","gk-util","☆ Favorites"),back=make("button","gk-util","⌫ Backspace"),space=make("button","gk-util","Space"),enter=make("button","gk-util","↵ New line");
    [recent,favs,back,space,enter].forEach(b=>{b.type="button";bottom.append(b)});
    recent.addEventListener("click",()=>{search.value="";phases.replaceChildren();cats.replaceChildren();render(read(RECENT_KEY).map(v=>({v})))});
    favs.addEventListener("click",()=>{search.value="";phases.replaceChildren();cats.replaceChildren();render(read(FAV_KEY).map(v=>({v})))});
    const save=make("button","gk-util","☆ Save last symbol");save.type="button";save.addEventListener("click",()=>{const v=read(RECENT_KEY)[0];if(v){const f=read(FAV_KEY).filter(x=>x!==v);f.unshift(v);write(FAV_KEY,f);save.textContent="★ Saved "+v}});tools.append(save);
    back.addEventListener("click",()=>{const s=target.selectionStart||0,e=target.selectionEnd||s;if(s===e&&s>0)target.setRangeText("",s-1,e,"end");else target.setRangeText("",s,e,"end");target.focus();target.dispatchEvent(new Event("input",{bubbles:true}))});
    space.addEventListener("click",()=>insert(target," "));enter.addEventListener("click",()=>insert(target,"\n"));
    const matrixToggle=make("button","","Matrix Builder");matrixToggle.type="button";matrixToggle.addEventListener("click",()=>{matrixBuilder.hidden=!matrixBuilder.hidden;if(!matrixBuilder.hidden)renderMatrixGrid()});templates.append(matrixToggle);
    function renderMatrixGrid(){
      const rows=Number(matrixRows.value||2),cols=Number(matrixCols.value||2);matrixGrid.replaceChildren();matrixGrid.style.gridTemplateColumns="repeat("+cols+",minmax(0,1fr))";
      for(let r=0;r<rows;r++)for(let col=0;col<cols;col++){const cell=make("input","gk-matrix-cell");cell.type="text";cell.value=r===col?"1":"0";cell.setAttribute("aria-label","Matrix row "+(r+1)+" column "+(col+1));matrixGrid.append(cell);}
    }
    matrixRows.addEventListener("change",renderMatrixGrid);matrixCols.addEventListener("change",renderMatrixGrid);
    matrixInsert.addEventListener("click",()=>{const rows=Number(matrixRows.value||2),cols=Number(matrixCols.value||2),cells=[...matrixGrid.querySelectorAll("input")].map(el=>el.value.trim()||"0");const lines=[];for(let r=0;r<rows;r++)lines.push(cells.slice(r*cols,(r+1)*cols).join(" & "));const slash=String.fromCharCode(92);insert(target,slash+"begin{bmatrix}"+lines.join(slash+slash)+slash+"end{bmatrix}");});
    renderMatrixGrid();
    const formulas=[["Fraction","\\frac{a}{b}"],["Square root","\\sqrt{}"],["Integral","\\int_{}^{}"],["Summation","\\sum_{i=1}^{n}"],["Limit","\\lim_{x\\to a}"],["Matrix","\\begin{bmatrix}a&b\\\\c&d\\end{bmatrix}"],["Power","x^{n}"],["Subscript","x_{n}"],["Derivative","\\frac{dy}{dx}"]];
    formulas.forEach(([label,value])=>{const b=make("button","",label);b.type="button";b.addEventListener("click",()=>insert(target,value));templates.append(b)});
    maths.addEventListener("click",()=>{const shouldOpen=panel.hidden||keyboardMode!=="math";panel.hidden=!shouldOpen;emojiPanel.hidden=true;handwritingPanel.hidden=true;handwriting.setAttribute("aria-expanded","false");keyboardMode="math";english.setAttribute("aria-expanded","false");maths.setAttribute("aria-expanded",String(shouldOpen));if(shouldOpen){search.value="";renderPhase();search.focus({preventScroll:true})}});
    emoji.addEventListener("click",()=>{emojiPanel.hidden=!emojiPanel.hidden;panel.hidden=true;handwritingPanel.hidden=true;handwriting.setAttribute("aria-expanded","false");maths.setAttribute("aria-expanded","false");english.setAttribute("aria-expanded","false")});
    handwriting.addEventListener("click",()=>{const open=handwritingPanel.hidden;handwritingPanel.hidden=!open;panel.hidden=true;emojiPanel.hidden=true;handwriting.setAttribute("aria-expanded",String(open));maths.setAttribute("aria-expanded","false");english.setAttribute("aria-expanded","false")});
    close.addEventListener("click",()=>{panel.hidden=true;maths.setAttribute("aria-expanded","false");english.setAttribute("aria-expanded","false")});
    document.addEventListener("keydown",ev=>{if(ev.key==="Escape"){panel.hidden=true;emojiPanel.hidden=true;handwritingPanel.hidden=true;handwriting.setAttribute("aria-expanded","false");maths.setAttribute("aria-expanded","false");english.setAttribute("aria-expanded","false")}});
    renderPhase();
  }
  function attachPageKeyboards(){
    // Explicit composers (chat + Group) keep their authored placement.
    const explicit=new Set();
    document.querySelectorAll("[data-ganitra-keyboard]").forEach(root=>{
      const selector=root.dataset.gkTarget;
      if(selector) {
        try { const target=document.querySelector(selector); if(target) explicit.add(target); }
        catch(_error) {}
      }
      init(root);
    });
    // Ganitra's maths/English keyboard is a site-wide tool, not a
    // Group-only widget. Attach it to ordinary answer, search, and
    // composition fields while leaving credentials/contact fields alone.
    const candidates=document.querySelectorAll("textarea, input:not([type]), input[type='text'], input[type='search']");
    let generated=0;
    candidates.forEach(target=>{
      if(explicit.has(target)||target.disabled||target.readOnly||
         target.dataset.noMathKeyboard!==undefined||
         target.closest("[data-ganitra-keyboard]")) return;
      const name=(target.name||"").toLowerCase();
      const autocomplete=(target.autocomplete||"").toLowerCase();
      if(/password|username|email|phone|mobile|otp|verification|student_name/.test(name)||
         /username|current-password|new-password|email|tel|one-time-code|name/.test(autocomplete)) return;
      if(target.type==="search" || target.tagName==="TEXTAREA" ||
         /question|answer|query|prompt|message|reply|content|expression|math|formula|title|description|feedback|search|topic/.test(name) ||
         target.hasAttribute("data-math-input")) {
        if(!target.id) target.id="ganitra-keyboard-target-"+(++generated);
        const root=make("div","");
        root.setAttribute("data-ganitra-keyboard","");
        root.dataset.gkTarget="#"+target.id;
        target.insertAdjacentElement("afterend",root);
        init(root);
      }
    });
  }
  if(document.readyState==="loading")
    document.addEventListener("DOMContentLoaded",attachPageKeyboards,{once:true});
  else attachPageKeyboards();
})();
