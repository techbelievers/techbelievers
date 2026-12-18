<h1 align="center">Hi, I'm Raj Patil 👋</h1>

<p align="center">
  <b>Java · Spring Boot · React/TypeScript developer from Pune, India</b><br/>
  I build practical, well-tested tools for Indian developers and businesses.
</p>

<p align="center">
  <a href="https://www.techbelievers.com"><img src="https://img.shields.io/badge/Website-techbelievers.com-0A66C2?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website"/></a>
  <a href="mailto:info@techbelievers.com"><img src="https://img.shields.io/badge/Email-info%40techbelievers.com-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
  <img src="https://img.shields.io/badge/Open%20to-opportunities-2ea44f?style=for-the-badge" alt="Open to opportunities"/>
</p>

---

### 🚀 Currently building: [India Utils](https://github.com/techbelievers/india-utils)

One toolkit that Indian apps keep rewriting: **GSTIN (with the GSTN check digit), PAN, IFSC, UPI, mobile, PIN code and vehicle-number validation**, plus **lakh/crore formatting and number-to-words**. It ships for both ecosystems from a single set of shared test vectors.

<p>
  <a href="https://www.npmjs.com/package/@techbelievers/india-utils"><img src="https://img.shields.io/npm/v/@techbelievers/india-utils?label=npm&logo=npm&color=CB3837" alt="npm"/></a>
  <a href="https://central.sonatype.com/artifact/io.github.techbelievers/india-utils"><img src="https://img.shields.io/maven-central/v/io.github.techbelievers/india-utils?label=Maven%20Central&logo=apachemaven&color=C71A36" alt="Maven Central"/></a>
  <a href="https://github.com/techbelievers/india-utils/actions/workflows/ci.yml"><img src="https://github.com/techbelievers/india-utils/actions/workflows/ci.yml/badge.svg" alt="CI"/></a>
  <a href="https://github.com/techbelievers/india-utils/stargazers"><img src="https://img.shields.io/github/stars/techbelievers/india-utils?style=flat&logo=github" alt="Stars"/></a>
  <a href="https://github.com/techbelievers/india-utils/labels/good%20first%20issue"><img src="https://img.shields.io/github/issues/techbelievers/india-utils/good%20first%20issue?color=7057ff&label=good%20first%20issues" alt="Good first issues"/></a>
</p>

```ts
validateGstin('27AAACR5055K1Z8'); // { valid: false, reason: 'INVALID_CHECKSUM' }
formatRupees(1234567.5);          // '₹12,34,567.50'
numberToWords(1250000);           // 'twelve lakh fifty thousand'
```

```java
public record SupplierRequest(@ValidGstin String gstin, @ValidPan String pan, @ValidUpiId String upi) {}
```

- 📦 Published on **npm** (TypeScript, ESM + CJS, zero dependencies) and **Maven Central** (Java 17+ core + **Spring Boot starter** with Bean Validation annotations)
- 🧪 470+ tests, with the **same test vectors run by Vitest and JUnit**, so the two implementations can't drift apart
- 🤝 **Contributors welcome.** New validators (Aadhaar/Verhoeff, CIN, TAN), Hindi and Marathi number-to-words, examples. See the [good first issues](https://github.com/techbelievers/india-utils/labels/good%20first%20issue).

---

### 🛠️ Tech I work with

**Backend**<br/>
<img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java"/>
<img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot"/>
<img src="https://img.shields.io/badge/Maven-C71A36?style=flat-square&logo=apachemaven&logoColor=white" alt="Maven"/>
<img src="https://img.shields.io/badge/JUnit%205-25A162?style=flat-square&logo=junit5&logoColor=white" alt="JUnit 5"/>
<img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js"/>

**Frontend**<br/>
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript"/>
<img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React"/>
<img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript"/>
<img src="https://img.shields.io/badge/Vitest-6E9F18?style=flat-square&logo=vitest&logoColor=white" alt="Vitest"/>

**Mobile & tooling**<br/>
<img src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android"/>
<img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git"/>
<img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"/>

---

### 📌 Projects

| Project | What it is | Stack |
| --- | --- | --- |
| [**india-utils**](https://github.com/techbelievers/india-utils) | Validation and formatting for Indian data, on npm and Maven Central | TypeScript · Java · Spring Boot |
| [**silentquotes**](https://github.com/techbelievers/silentquotes) | Android app to discover and share quotes, images and thoughts | Java · Android |
| [**AsiaCountries**](https://github.com/techbelievers/AsiaCountries) | Offline-first country data from a REST API using the Room persistence library | Java · Android · Room |
| [**techbelievers.com**](https://www.techbelievers.com) | Free online tools website | Web |

---

### 🌱 Right now

- Growing **India Utils** and welcoming first-time open-source contributors (Hacktoberfest / GSSoC friendly)
- Writing clean, tested **Spring Boot** services and **React + TypeScript** front ends
- Happy to talk about **Java backends, developer tooling and Indian fintech/GST formats**

<p align="center"><i>If India Utils saves you a regex, a ⭐ on the repo helps others find it.</i></p>
