const translations = {
en:{
welcomeTag:"EXPERIMENTAL AI SECURITY LAB",welcomeKicker:"URL INTELLIGENCE · MACHINE LEARNING · SHAP",welcomeSubtitle:"See the signals. Question the link.",enter:"ENTER PHISHGUARD",welcomeDisclaimer:"An experimental student project. Predictions can be wrong.",welcomeBottom:"BUILT TO EXPLORE · NOT TO GUARANTEE",labStatus:"LOCAL MODEL · READY",navigation:"NAVIGATION",experimentalBadge:"EXPERIMENTAL BUILD",navScan:"Scan website",navScanSub:"Analyze a URL",navAbout:"Learn more",navAboutSub:"How the model works",navJourney:"Product journey",navJourneySub:"How it was built",menuReady:"Analysis engine available",scannerEyebrow:"URL THREAT INTELLIGENCE",scannerTitle:'Scan the <span>unknown.</span>',scannerDesc:"Inspect URL patterns with machine learning, then explore what influenced the result.",warningTitle:"EXPERIMENTAL PRODUCT — USE WITH CAUTION",warningText:"PhishGuard is under development. It can miss phishing websites or flag legitimate ones. Results are for reference only and never guarantee safety.",inputPanel:"URL ANALYSIS CONSOLE",scannerVisualLabel:"LIVE URL SCAN SYSTEM",radarClickHint:"CLICK THE CENTER LOGO TO ANALYZE",radarNodeOne:"URL STRUCTURE",radarNodeTwo:"MODEL ENGINE",radarNodeThree:"EXPLAINABLE AI",radarIdle:"SYSTEM READY",radarRunning:"SCANNING URL",radarDone:"SCAN COMPLETE",radarFooter:"TEXT-BASED INSPECTION · NO WEBSITE VISIT",urlLabel:"Website address",analyze:"Analyze URL",urlHint:"Include http:// or https://. Do not enter passwords or private information.",textOnly:"TEXT-ONLY ANALYSIS",readyStatus:"Ready when you are.",reportLabel:"MODEL REPORT",reportTitle:'Prediction <span>overview</span>',phishScore:"Phishing class score",benignScore:"Benign class score",scoreDisclaimer:"Model score only — not a verified real-world probability.",shapLabel:"MODEL INTERPRETABILITY",shapTitle:"What influenced the result?",shapIntro:"Positive values push toward the phishing class; negative values push away from it.",positiveLegend:"Toward phishing",negativeLegend:"Away from phishing",shapCaveat:"SHAP explains model behavior. It does not prove a website is malicious or safe.",resultReminder:"Verify suspicious links through trusted sources. Never rely on this prediction alone.",aboutEyebrow:"THE IDEAS BEHIND THE MODEL",aboutTitle:'Understand the <span>signals.</span>',aboutDesc:"PhishGuard studies URL structure, not the website's live content.",featureTitle:"URL feature extraction",featureDesc:"The current pipeline derives 19 numeric signals from the URL string, such as URL length, hostname structure, HTTPS usage, suspicious keywords and encoded content.",modelTitle:"Random Forest V4",modelDesc:"The trained model returns a class prediction and model scores. These scores are not guaranteed to match real-world risk or probability.",explainTitle:"SHAP explanations",explainDesc:"SHAP estimates how each feature contributes to this model output. It explains model behavior, not the true intent or safety of a website.",methodNote:"For safety, PhishGuard analyzes the submitted URL as text and does not visit it. Avoid entering secrets or private tokens in URLs.",journeyEyebrow:"BUILT STEP BY STEP",journeyTitle:'From idea to <span>prototype.</span>',journeyDesc:"A student project exploring machine learning and explainable AI.",stageOne:"FOUNDATION",stageOneTitle:"Prepare the model pipeline",stageOneDesc:"Connect the existing Random Forest V4 model and keep the feature order consistent with the training pipeline.",stageTwo:"BACKEND",stageTwoTitle:"Build URL analysis API",stageTwoDesc:"Validate the input, extract features, request a model prediction and calculate SHAP contributions.",stageThree:"EXPERIENCE",stageThreeTitle:"Design the Security Lab",stageThreeDesc:"Create a branded welcome screen, an animated scanner and readable explanations with a bilingual interface.",stageFour:"NEXT · VALIDATION",stageFourTitle:"Test, measure and improve",stageFourDesc:"Evaluate false positives and false negatives on held-out examples before making stronger claims about performance.",creatorEyebrow:"PROJECT CREATOR",creatorDesc:"PhishGuard is an experimental learning project. Its interface and model are works in progress.",footerNote:"Experimental project · Educational use",status:[ "Checking URL format…","Extracting URL features…","Running Random Forest V4…","Calculating SHAP explanation…" ],working:"Analyzing URL patterns…",enterUrl:"Please enter a URL first.",analysisError:"Could not analyze this URL.",predictionPhish:"MODEL LEANS: PHISH",predictionBenign:"MODEL LEANS: BENIGN",predictionOther:"MODEL PREDICTION",positive:"Toward phishing",negative:"Away from phishing",
changeMode:"Change mode",modeEyebrow:"CHOOSE A SCAN MODE",modeTitle:"How would you like to scan?",modeDescription:"Choose the level of detail that works for you.",basicModeTitle:"Basic scan",basicModeDesc:"A clear risk level, a visual result and simple advice.",advancedModeTitle:"Advanced scan",advancedModeDesc:"View model scores and the factors that influenced the prediction.",modeNote:"Both modes use the same URL analysis model.",basicEyebrow:"WEBSITE CHECK",basicTitle:'Check the <span>risk level.</span>',basicDescription:"Enter a website address, then press the gauge to scan it.",basicWarning:"Results are for reference only. PhishGuard analyzes the URL structure and does not visit the website.",basicInputTitle:"WEBSITE ADDRESS",basicUrlHint:"Enter the full URL, including http:// or https://.",tapToScan:"CLICK TO SCAN",waitingForScan:"READY TO CHECK",basicReasonEyebrow:"ANALYSIS RESULT",basicReasonTitle:"Why did it get this result?",basicAdviceTitle:"What should you do?",viewAdvanced:"View advanced results",basicScoreNote:"This level is based on the model score, not a verified real-world probability.",basicScoreLabel:"PHISHING SCORE",basicReady:"Enter a URL, then press the gauge to scan.",basicWorking:"Checking the URL…",basicNoResult:"No result was returned for this URL.",basicError:"We could not analyze this URL.",basicRiskLow:"The model found fewer URL patterns associated with phishing. This does not guarantee the website is safe.",basicRiskFairlyLow:"The model leans toward a lower phishing score, but the website has not been verified as safe.",basicRiskMedium:"The model found mixed signals. Check the website address carefully before sharing information.",basicRiskFairlyHigh:"The model score leans toward phishing. Avoid entering personal details until you verify the website.",basicRiskHigh:"The model score is high for phishing. Do not enter passwords or payment details unless you can verify the website.",basicAdviceLow:"Still check the domain carefully and avoid sharing sensitive information if anything looks unusual.",basicAdviceHigh:"Open the official website directly instead of following an unfamiliar link. Do not enter passwords, one-time codes or banking details.",featureUrlLength:"The URL length influenced the model's result.",featureHost:"The website address structure influenced the model's result.",featureHttps:"The use of HTTPS influenced the model's result. HTTPS alone does not prove a website is safe.",featureKeyword:"Words in the URL influenced the model's result.",featureEncoding:"Encoded characters in the URL influenced the model's result.",featurePath:"The URL path structure influenced the model's result.",featureGeneric:"Some URL patterns influenced the model's result."},
vi:{
welcomeTag:"PHÒNG THÍ NGHIỆM AI SECURITY · BẢN THỬ NGHIỆM",welcomeKicker:"PHÂN TÍCH URL · HỌC MÁY · SHAP",welcomeSubtitle:"Nhìn vào tín hiệu. Cẩn trọng với liên kết.",enter:"BẮT ĐẦU VỚI PHISHGUARD",welcomeDisclaimer:"Dự án sinh viên đang thử nghiệm. Dự đoán có thể sai.",welcomeBottom:"KHÁM PHÁ CÔNG NGHỆ · KHÔNG ĐẢM BẢO TUYỆT ĐỐI",labStatus:"MÔ HÌNH CỤC BỘ · SẴN SÀNG",navigation:"ĐIỀU HƯỚNG",experimentalBadge:"BẢN THỬ NGHIỆM",navScan:"Quét website",navScanSub:"Phân tích một URL",navAbout:"Tìm hiểu thêm",navAboutSub:"Cách mô hình hoạt động",navJourney:"Quá trình tạo sản phẩm",navJourneySub:"Các bước phát triển",menuReady:"Hệ thống phân tích sẵn sàng",scannerEyebrow:"PHÂN TÍCH RỦI RO URL",scannerTitle:'Nhận diện <span>lừa đảo </span> trước khi nó bắt đầu',scannerDesc:"Phân tích cấu trúc URL bằng học máy, và xem những yếu tố ảnh hưởng đến kết quả dự đoán.",warningTitle:"LƯU Ý: ĐÂY LÀ SẢN PHẨM THỬ NGHIỆM ",warningText:"PhishGuard đang trong quá trình phát triển. Hệ thống có thể bỏ sót website lừa đảo hoặc cảnh báo nhầm website hợp pháp. Kết quả chỉ mang tính tham khảo và không đảm bảo an toàn.",inputPanel:"BẢNG ĐIỀU KHIỂN PHÂN TÍCH URL",scannerVisualLabel:"HỆ THỐNG QUÉT URL TRỰC QUAN",radarClickHint:"NHẤN LOGO Ở GIỮA ĐỂ PHÂN TÍCH",radarNodeOne:"CẤU TRÚC URL",radarNodeTwo:"BỘ MÁY MÔ HÌNH",radarNodeThree:"AI PHÂN TÍCH",radarIdle:"HỆ THỐNG SẴN SÀNG",radarRunning:"ĐANG QUÉT URL",radarDone:"ĐÃ QUÉT XONG",radarFooter:"PHÂN TÍCH VĂN BẢN · KHÔNG TRUY CẬP WEBSITE",urlLabel:"Địa chỉ website",analyze:"Phân tích URL",urlHint:"Nhập cả http:// hoặc https://. Không nhập mật khẩu hay thông tin riêng tư.",textOnly:"CHỈ PHÂN TÍCH VĂN BẢN",readyStatus:"Sẵn sàng khi cậu bắt đầu.",reportLabel:"BÁO CÁO MÔ HÌNH",reportTitle:'Tổng quan <span>dự đoán</span>',phishScore:"Tỉ lệ lớp lừa đảo",benignScore:"Tỉ lệ lớp an toàn",scoreDisclaimer:"Chỉ là điểm số mô hình, không phải xác suất thực tế đã được xác minh.",shapLabel:"GIẢI THÍCH MÔ HÌNH",shapTitle:"Điều gì ảnh hưởng đến kết quả?",shapIntro:"Giá trị dương đẩy dự đoán về lớp lừa đảo; giá trị âm đẩy dự đoán ra xa lớp này.",positiveLegend:"Hướng về lớp lừa đảo",negativeLegend:"Rời xa lớp lừa đảo",shapCaveat:"SHAP giải thích hành vi mô hình, không chứng minh website độc hại hay an toàn.",resultReminder:"Hãy xác minh liên kết đáng ngờ qua nguồn đáng tin cậy. Đừng chỉ dựa vào dự đoán này.",aboutEyebrow:"Ý TƯỞNG ĐẰNG SAU MÔ HÌNH",aboutTitle:'Hiểu các <span>tín hiệu.</span>',aboutDesc:"PhishGuard phân tích cấu trúc URL, không truy cập nội dung trực tiếp của website.",featureTitle:"Trích xuất đặc trưng URL",featureDesc:"Quy trình hiện tại tạo 19 đặc trưng số từ chuỗi URL, chẳng hạn độ dài URL, cấu trúc hostname, HTTPS, từ khóa đáng ngờ và nội dung mã hóa.",modelTitle:"Random Forest V4",modelDesc:"Mô hình đã huấn luyện trả về nhãn dự đoán và điểm số. Các điểm này không đảm bảo phản ánh đúng rủi ro hoặc xác suất ngoài thực tế.",explainTitle:"Giải thích bằng SHAP",explainDesc:"SHAP ước tính mức đóng góp của từng đặc trưng vào đầu ra mô hình. Nó giải thích hành vi mô hình, không xác nhận ý đồ hay mức an toàn thực sự của website.",methodNote:"Để an toàn, PhishGuard phân tích URL dưới dạng văn bản và không truy cập website. Tránh nhập bí mật hoặc token riêng tư trong URL.",journeyEyebrow:"XÂY DỰNG TỪNG BƯỚC",journeyTitle:'Từ ý tưởng đến <span>bản thử nghiệm.</span>',journeyDesc:"Dự án học tập khám phá học máy và trí tuệ nhân tạo có thể giải thích.",stageOne:"NỀN TẢNG",stageOneTitle:"Chuẩn bị quy trình mô hình",stageOneDesc:"Kết nối mô hình Random Forest V4 hiện có và giữ đúng thứ tự đặc trưng của quy trình huấn luyện.",stageTwo:"BACKEND",stageTwoTitle:"Xây dựng API phân tích URL",stageTwoDesc:"Kiểm tra dữ liệu đầu vào, trích xuất đặc trưng, dự đoán bằng mô hình và tính đóng góp SHAP.",stageThree:"TRẢI NGHIỆM",stageThreeTitle:"Thiết kế Security Lab",stageThreeDesc:"Tạo màn chào có nhận diện riêng, máy quét hoạt ảnh và phần giải thích dễ đọc với giao diện song ngữ.",stageFour:"TIẾP THEO · KIỂM ĐỊNH",stageFourTitle:"Kiểm thử, đo lường và cải thiện",stageFourDesc:"Đánh giá cảnh báo nhầm và bỏ sót trên dữ liệu kiểm tra trước khi đưa ra tuyên bố mạnh hơn về hiệu năng.",creatorEyebrow:"NGƯỜI TẠO DỰ ÁN",creatorDesc:"PhishGuard là dự án học tập đang thử nghiệm. Giao diện và mô hình vẫn đang được hoàn thiện.",footerNote:"Dự án thử nghiệm · Phục vụ học tập",status:[ "Đang kiểm tra định dạng URL…","Đang trích xuất đặc trưng URL…","Đang chạy Random Forest V4…","Đang tính phần giải thích SHAP…" ],working:"Đang phân tích cấu trúc URL…",enterUrl:"Cậu nhập URL trước nha.",analysisError:"Không thể phân tích URL này.",predictionPhish:"MÔ HÌNH NGHIÊNG VỀ PHISH",predictionBenign:"MÔ HÌNH NGHIÊNG VỀ BENIGN",predictionOther:"DỰ ĐOÁN CỦA MÔ HÌNH",positive:"Hướng về lớp lừa đảo",negative:"Hướng về lớp an toàn"}
};
let lang="en", processingTimer=null;
const $=id=>document.getElementById(id);
function setLanguage(next){
 lang=next;document.documentElement.lang=lang;
 document.querySelectorAll("[data-i18n]").forEach(el=>{const key=el.dataset.i18n,val=translations[lang][key];if(typeof val==="string")el.innerHTML=val;});
 $("languageToggle").textContent=lang==="en"?"EN / VI":"VI / EN";
 $("urlInput").placeholder=lang==="en"?"https://example.com":"https://vidu.com";
 if($("predictionBadge").dataset.kind)setBadge($("predictionBadge").dataset.kind);
 if(window.lastAnalysis)renderExplanations(window.lastAnalysis.explanations||[]);
 if(window.lastAnalysis && $("page-basic").classList.contains("active-page") && !$("basicResults").classList.contains("hidden"))renderBasicResult(window.lastAnalysis);
}
$("languageToggle").addEventListener("click",()=>setLanguage(lang==="en"?"vi":"en"));
$("enterButton").addEventListener("click",()=>{
 $("welcomeScreen").classList.add("leaving");
 document.body.classList.remove("welcome-mode");
 $("appShell").classList.add("entered");$("appShell").setAttribute("aria-hidden","false");
 $("mainContent").classList.add("mode-hidden");
 window.setTimeout(()=>{$("welcomeScreen").style.display="none";showModePicker();},550);
});
function showModePicker(){
 $("modePicker").classList.add("visible");
 $("mainContent").classList.add("mode-hidden");
 window.scrollTo({top:0,behavior:"smooth"});
}
function openPage(page){
 $("modePicker").classList.remove("visible");
 $("mainContent").classList.remove("mode-hidden");
 document.querySelectorAll(".page").forEach(section=>section.classList.toggle("active-page",section.id===`page-${page}`));
 document.querySelectorAll(".nav-item").forEach(item=>item.classList.toggle("active",item.dataset.page===page));
 window.scrollTo({top:0,behavior:"smooth"});
}
$("chooseBasicMode").addEventListener("click",()=>openPage("basic"));
$("chooseAdvancedMode").addEventListener("click",()=>{openPage("scanner");$("urlInput").focus({preventScroll:true});});
$("modeSwitchButton").addEventListener("click",showModePicker);
$("basicToAdvancedButton").addEventListener("click",()=>{
 const url=$("basicUrlInput").value.trim();$("urlInput").value=url;openPage("scanner");
 if(window.lastAnalysis)renderResult(window.lastAnalysis);
 $("urlInput").focus({preventScroll:true});
});
function openMenu(open){
 $("sideMenu").classList.toggle("open",open);$("navScrim").classList.toggle("open",open);
 $("menuButton").setAttribute("aria-expanded",String(open));
}
$("menuButton").addEventListener("click",()=>openMenu(!$("sideMenu").classList.contains("open")));
$("closeMenu").addEventListener("click",()=>openMenu(false));
$("navScrim").addEventListener("click",()=>openMenu(false));
document.querySelectorAll(".nav-item").forEach(btn=>btn.addEventListener("click",()=>{
 const page=btn.dataset.page;
 openPage(page);openMenu(false);
}));
function setStatus(text,type=""){
 $("statusText").textContent=text;
 $("scanStatus").className=`scan-status ${type}`;
}
function setBadge(kind){
 const badge=$("predictionBadge");badge.dataset.kind=kind;badge.className="prediction-badge";
 if(kind==="phish"){badge.textContent=translations[lang].predictionPhish;badge.classList.add("phish");}
 else if(kind==="benign"){badge.textContent=translations[lang].predictionBenign;badge.classList.add("benign");}
 else badge.textContent=translations[lang].predictionOther;
}
function renderExplanations(items){
 const target=$("explanations");target.replaceChildren();
 const maxAbs=Math.max(0.000001,...items.map(x=>Math.abs(Number(x.shap_value)||0)));
 items.forEach(item=>{
  const row=document.createElement("div");row.className="explanation-row";
  const name=document.createElement("div");name.className="feature-name";name.textContent=item.feature;
  const track=document.createElement("div");track.className="bar-track";
  const fill=document.createElement("div");const positive=Number(item.shap_value)>=0;
  fill.className=`bar-fill ${positive?"positive":"negative"}`;
  fill.style.width=`${Math.max(1.5,Math.abs(Number(item.shap_value)||0)/maxAbs*49)}%`;track.appendChild(fill);
  const value=document.createElement("div");value.className="shap-number";const v=Number(item.shap_value)||0;
  value.textContent=`${v>0?"+":""}${v.toFixed(4)}`;
  row.append(name,track,value);target.appendChild(row);
 });
}
function renderResult(data){
 window.lastAnalysis=data;$("results").classList.remove("hidden");
 const phish=Math.max(0,Math.min(1,Number(data.phish_score)||0)),benign=Math.max(0,Math.min(1,Number(data.benign_score)||0));
 $("phishScore").textContent=(phish*100).toFixed(2);$("benignScore").textContent=(benign*100).toFixed(2);
 $("phishMeter").style.width=`${phish*100}%`;$("benignMeter").style.width=`${benign*100}%`;
 setBadge(data.prediction==="phish"?"phish":data.prediction==="benign"?"benign":"other");
 renderExplanations(data.explanations||[]);
 $("results").scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});
}
$("radarAnalyzeButton").addEventListener("click",()=> $("scanForm").requestSubmit());

$("scanForm").addEventListener("submit",async event=>{
 event.preventDefault();const url=$("urlInput").value.trim();
  const scanStartedAt=performance.now();
 if(!url){setStatus(translations[lang].enterUrl,"error");return;}
 const panel=document.querySelector(".scanner-panel"),button=$("radarAnalyzeButton");
 button.disabled=true;panel.classList.add("is-processing");$("radarCoreText").textContent=translations[lang].radarRunning;$("radarCoreSub").textContent="RANDOM FOREST V4  ·  SHAP";$("results").classList.add("hidden");
 setStatus(translations[lang].status[0],"loading");
 let stage=0;processingTimer=window.setInterval(()=>{stage=(stage+1)%translations[lang].status.length;setStatus(translations[lang].status[stage],"loading");},850);
 try{
  const response=await fetch("/api/analyze",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({url})});
  const data=await response.json();
  const remainingScanTime=Math.max(0,2200-(performance.now()-scanStartedAt));
  if(remainingScanTime>0)await new Promise(resolve=>setTimeout(resolve,remainingScanTime));
  if(!response.ok||!data.success)throw new Error(data.error||translations[lang].analysisError);
  renderResult(data);$("radarCoreText").textContent=translations[lang].radarDone;$("radarCoreSub").textContent="MODEL RESPONSE RECEIVED";setStatus(lang==="vi"?"Phân tích hoàn tất.":"Analysis complete.","success");
 }catch(error){setStatus(error.message||translations[lang].analysisError,"error");}
 finally{if(processingTimer!==null){clearInterval(processingTimer);processingTimer=null;}panel.classList.remove("is-processing");$("radarAnalyzeButton").disabled=false;if(!$("results").classList.contains("hidden")){$("radarCoreText").textContent=translations[lang].radarDone;}else{$("radarCoreText").textContent=translations[lang].radarIdle;$("radarCoreSub").textContent="URL INTELLIGENCE";}button.disabled=false;}
});
const featureTextKeys={
 url_length:"featureUrlLength",hostname_length:"featureHost",dot_count:"featureHost",subdomain_count:"featureHost",host_is_ip:"featureHost",hyphen_count:"featureHost",uses_https:"featureHttps",has_at_symbol:"featureHost",path_length:"featurePath",path_depth:"featurePath",query_param_count:"featurePath",digit_ratio:"featureUrlLength",has_suspicious_keyword:"featureKeyword",has_double_slash_path:"featurePath",percent_encoded_count:"featureEncoding",has_punycode:"featureHost",nested_url_count:"featurePath",has_encoded_url:"featureEncoding",suspicious_path_keyword:"featureKeyword"
};
function basicSetStatus(text,type=""){$("basicStatusText").textContent=text;$("basicScanStatus").className=`scan-status ${type}`;}
function basicRiskLevel(score){
 if(score<=.2)return {label:"AN TOÀN",en:"SAFE",color:"#22c55e",gif:"warning1",reason:"basicRiskLow",advice:"basicAdviceLow"};
 if(score<=.4)return {label:"KHÁ AN TOÀN",en:"FAIRLY SAFE",color:"#84cc16",gif:"warning2",reason:"basicRiskFairlyLow",advice:"basicAdviceLow"};
 if(score<=.6)return {label:"RỦI RO",en:"RISK",color:"#eab308",gif:"warning3",reason:"basicRiskMedium",advice:"basicAdviceHigh"};
 if(score<=.8)return {label:"KHÁ NGUY HIỂM",en:"FAIRLY DANGEROUS",color:"#f97316",gif:"warning4",reason:"basicRiskFairlyHigh",advice:"basicAdviceHigh"};
 return {label:"NGUY HIỂM",en:"DANGEROUS",color:"#ef4444",gif:"warning5",reason:"basicRiskHigh",advice:"basicAdviceHigh"};
}
function showBasicGif(name){
 const img=$("basicRiskGif"),placeholder=$("basicGifPlaceholder"),column=$("basicGifColumn");
 column.setAttribute("aria-hidden",name==="empty"?"true":"false");
 img.hidden=true;
 img.onerror=()=>{img.hidden=true;placeholder.hidden=false;column.setAttribute("aria-hidden","true");};
 img.onload=()=>{img.hidden=false;placeholder.hidden=true;column.setAttribute("aria-hidden","false");};
 img.src=`/static/img/risk/${name}.gif`;
}
function explainBasicResult(data,level){
 const top=(data.explanations||[]).filter(x=>Number(x.shap_value)>0).sort((a,b)=>Number(b.shap_value)-Number(a.shap_value))[0];
 if(!top)return translations[lang][level.reason];
 const key=featureTextKeys[top.feature]||"featureGeneric";
 const mapped=translations[lang][key]||translations[lang].featureGeneric;
 return mapped;
}
function renderBasicResult(data){
 const score=Math.max(0,Math.min(1,Number(data.phish_score)||0));
 const level=basicRiskLevel(score),layout=$("basicScanLayout");
 layout.classList.remove("is-processing");layout.classList.add("is-result");layout.style.setProperty("--risk-color",level.color);
 $("basicGaugeValue").textContent=`${Math.round(score*100)}%`;
 $("basicGaugeHint").textContent=lang==="vi"?"ĐIỂM PHISHING":"PHISHING SCORE";
 $("basicGaugeLabel").textContent=lang==="vi"?level.label:level.en;
 $("basicGaugeLabel").style.color=level.color;
 $("basicGaugeValue").style.color=level.color;
 $("basicReasonText").textContent=explainBasicResult(data,level);
 $("basicAdviceText").textContent=translations[lang][level.advice];
 $("basicResults").classList.remove("hidden");
 showBasicGif(level.gif);
 basicSetStatus(lang==="vi"?"Đã phân tích xong URL.":"URL analysis complete.","success");
}
$("basicAnalyzeButton").addEventListener("click",()=>$("basicScanForm").requestSubmit());
$("basicScanForm").addEventListener("submit",async event=>{
 event.preventDefault();const input=$("basicUrlInput"),url=input.value.trim(),button=$("basicAnalyzeButton"),layout=$("basicScanLayout");
 if(!url){basicSetStatus(lang==="vi"?"Cậu nhập URL trước nha.":"Please enter a URL first.","error");input.focus();return;}
 let parsed;try{parsed=new URL(url);}catch{basicSetStatus(lang==="vi"?"Địa chỉ URL chưa đúng định dạng.":"This URL format does not look right.","error");showBasicGif("empty");return;}
 if(!["http:","https:"].includes(parsed.protocol)||!parsed.hostname||parsed.username||parsed.password){basicSetStatus(lang==="vi"?"URL cần bắt đầu bằng http:// hoặc https:// và không chứa thông tin đăng nhập.":"Use a valid http:// or https:// URL without login credentials.","error");showBasicGif("empty");return;}
 button.disabled=true;layout.classList.add("is-processing");layout.classList.remove("is-result");$("basicGifColumn").setAttribute("aria-hidden","true");$("basicRiskGif").hidden=true;$("basicResults").classList.add("hidden");$("basicGaugeIcon").textContent="◌";$("basicGaugeValue").textContent="…";$("basicGaugeHint").textContent=lang==="vi"?"ĐANG QUÉT":"SCANNING";$("basicGaugeLabel").textContent=lang==="vi"?"ĐANG PHÂN TÍCH":"ANALYZING";basicSetStatus(translations[lang].basicWorking,"loading");
 try{
  const response=await fetch("/api/analyze",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({url})});
  const data=await response.json();
  if(!response.ok||!data.success)throw new Error(data.error||translations[lang].basicError);
  window.lastAnalysis=data;window.lastBasicUrl=url;renderBasicResult(data);
 }catch(error){layout.classList.remove("is-processing","is-result");$("basicGaugeIcon").textContent="!";$("basicGaugeValue").textContent="—";$("basicGaugeHint").textContent=lang==="vi"?"CHƯA CÓ KẾT QUẢ":"NO RESULT";$("basicGaugeLabel").textContent=lang==="vi"?"KHÔNG THỂ PHÂN TÍCH":"SCAN FAILED";$("basicResults").classList.add("hidden");showBasicGif("empty");basicSetStatus(error.message||translations[lang].basicError,"error");
 }finally{button.disabled=false;}
});

/* Ambient connected particles: lightweight canvas animation with reduced-motion support. */
(()=>{
 const canvas=$("particleCanvas"),ctx=canvas.getContext("2d");let w=0,h=0,particles=[],raf=0;
 const reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
 function resize(){w=canvas.width=Math.floor(innerWidth*devicePixelRatio);h=canvas.height=Math.floor(innerHeight*devicePixelRatio);canvas.style.width=innerWidth+"px";canvas.style.height=innerHeight+"px";ctx.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0);
  const count=Math.min(85,Math.max(28,Math.floor(innerWidth/17)));particles=Array.from({length:count},()=>({x:Math.random()*innerWidth,y:Math.random()*innerHeight,vx:(Math.random()-.5)*.23,vy:(Math.random()-.5)*.23,r:Math.random()*1.5+.45,hue:Math.random()>.55?188:257,phase:Math.random()*6.28}));
 }
 function draw(){
  ctx.clearRect(0,0,innerWidth,innerHeight);
  for(let i=0;i<particles.length;i++){
   const p=particles[i];if(!reduced){p.x+=p.vx;p.y+=p.vy;p.phase+=.012;if(p.x<-10)p.x=innerWidth+10;if(p.x>innerWidth+10)p.x=-10;if(p.y<-10)p.y=innerHeight+10;if(p.y>innerHeight+10)p.y=-10;}
   const alpha=.28+.28*(Math.sin(p.phase)+1)/2;
   ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);ctx.fillStyle=`hsla(${p.hue},95%,72%,${alpha})`;ctx.fill();
   for(let j=i+1;j<particles.length;j++){const q=particles[j],dx=p.x-q.x,dy=p.y-q.y,d=Math.hypot(dx,dy);if(d<115){ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.strokeStyle=`rgba(93,177,226,${(1-d/115)*.12})`;ctx.lineWidth=.65;ctx.stroke();}}
  }
  if(!reduced)raf=requestAnimationFrame(draw);
 }
 resize();draw();window.addEventListener("resize",()=>{cancelAnimationFrame(raf);resize();draw();},{passive:true});
})();
setLanguage("en");
