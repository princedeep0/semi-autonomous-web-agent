# Semi-Autonomous Web Interaction Agent

## Project ka Overview
Is project ka goal ek aisa **semi-autonomous web agent** banana hai jo:
- Real website open kare
- Page ko observe kare
- Runtime par decision le
- Reasoning ke saath recommendation de
- Lekin final action (login, buy, payment) **human ke control me chhode**

---

## Problem Statement
Real websites dynamic hoti hain.  
Hard-coded automation aksar fail ho jati hai.

Isliye maine ek aisa agent design kiya jo:
- Website ke structure ko runtime par samjhe
- Partial data ke saath bhi decision le sake
- Apni reasoning explain kare

---

## Agent ka Flow (Architecture)

User Prompt  
↓  
Planner (Prompt ko samajhta hai)  
↓  
Browser Agent (Website open karta hai)  
↓  
Observer (Page se data leta hai)  
↓  
Decision Engine (Comparison + scoring)  
↓  
Final Recommendation  
↓  
Human decides (Human-in-the-loop)

---

## Agent kaise kaam karta hai

1. User ek natural language prompt deta hai (`prompt.txt`)
2. Planner us prompt ka intent samajhta hai
3. Agent browser me real website open karta hai
4. Page ke elements observe karta hai
5. Decision engine options ko score karta hai
6. Agent best option recommend karta hai
7. Final action human ke upar chhod deta hai

---

## Example Use Case

Prompt:
Go to Amazon India, search for AFCAT exam books and recommend the best one.

Agent kya karta hai:
- Amazon open karta hai
- Books observe karta hai
- Rating aur popularity compare karta hai
- Best book recommend karta hai with reasoning

---

## Design Decisions (kyon aisa banaya)

### Semi-autonomous kyon?
- Login, payment jaise actions risky hote hain
- Isliye agent sirf recommendation deta hai
- Final decision human leta hai

### Heavy AI / LLM kyon use nahi kiya?
- Structured data (rating, price) ke liye heuristics zyada reliable hote hain
- Logic explainable rehta hai
- Future me AI add kiya ja sakta hai

---

## Limitations
- Website ke DOM change hone par kuch data miss ho sakta hai
- Review count hamesha accessible nahi hota
- Agent auto-buy ya login nahi karta (intentional)

---

## Future Improvements
- Review sentiment analysis ke liye AI add karna
- Planner ko aur domains ke liye extend karna
- Confidence score add karna

---

## Conclusion
Yeh project ek real-world **thinking agent** dikhata hai jo:
- Observe karta hai
- Reasoning karta hai
- Recommendation deta hai
- Aur human ko control me rakhta hai
