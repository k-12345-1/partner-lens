// Public-source account research as of 2026-12-29. Named roles are documented;
// suggested introductions, scope, risks and next steps are hypotheses, not existing relationships.
const INTEL = {
  "MGMA": {
    person:"Chris DeRienzo, MD, MPP", role:"Incoming CEO (effective Jan 4, 2027); sponsor, not initial outreach contact",
    source:"https://www.mgma.com/press/mgma-names-chris-derienzo-ceo",
    route:"Approach the DataDive research team through MGMA's public benchmarking contact; ask the channel owner about an existing association relationship first.",
    routeUrl:"https://www.mgma.com/contact",
    value:"Member education, opt-in comparison of billing workflow performance, and a credible independent methodology.",
    candid:"Reach practice administrators through a trusted educational channel; capture opt-in discovery requests, not the entire membership as leads.",
    reach:"15,000+ member medical group practices (association reach, not addressable customers).",
    milestone:"One 25-minute research scoping call; confirm whether touchless claims adds value beyond existing DataDive claims metrics.",
    risk:"Research independence, consent, data rights, specialty/payer mix and comparable definitions; no member list or patient data.",
    ask:"Would the DataDive team explore a small, opt-in benchmarking pilot alongside its existing claims and denial measures?",
    fit:"Strong audience overlap; education/research motion", access:"Public research contact; internal introduction unknown", conflict:"Low product overlap, but research neutrality is essential", confidence:"Primary role and member reach; commercial fit untested",
    brief:true
  },
  "Revelstoke Capital Partners": {
    person:"Andrew Thoma", role:"Managing Director, Strategic Partnerships & Value Creation, Portfolio Transformation Group",
    source:"https://revelstokecapital.com/team/andrew-thoma/",
    route:"Ask the investor-channel lead to check shared investors and any Portfolio Transformation Group relationship; otherwise use firm's public team route.",
    routeUrl:"https://revelstokecapital.com/team/",
    value:"Common medical billing diagnostics and a repeatable evaluation template for portfolio operators.",
    candid:"Potential warm introductions to relevant provider CFOs; repeatable portfolio channel instead of a single account.",
    reach:"Multiple healthcare platforms; count of medically billing, in-scope practices not yet validated.",
    milestone:"Identify two in-scope portfolio companies and one operator willing to evaluate a workflow; exclude dental-only businesses.",
    risk:"Portfolio companies may have incumbent billing contracts or separate procurement authority; check medical versus dental claims.",
    ask:"Could we compare notes on two medical provider groups where billing standardization is a 2027 priority?",
    fit:"Portfolio transformation and provider services", access:"Named strategic partnerships owner; warm route unconfirmed", conflict:"Incumbent vendors and portfolio autonomy", confidence:"Primary team profile; portfolio opportunity not verified"
  },
  "ECLAT Health and Advantum Health": {
    person:"Tammy Taylor", role:"CEO of Advantum Health, identified in acquisition announcement",
    source:"https://www.fidelity.com/news/article/mergers-and-acquisitions/202612141505BIZWIRE_USPR_____20261211_BW646804",
    route:"Check RCM channel owner for overlap or an existing relationship; request a conversation with the post-merger technology/integration lead via management.",
    routeUrl:"https://www.gulfcapital.com/2026/06/gulf-capital-announces-successful-exit-from-eclat-health-solutions-a-leading-healthcare-revenue-cycle-management-and-risk-adjustment-platform-following-a-ten-fold-increase-in-profitability",
    value:"Evaluate narrowly scoped automation that complements existing platforms during integration, if a genuine gap exists.",
    candid:"A possible workflow-level pilot with a scaled RCM operator, not a presumed platform replacement.",
    reach:"Ambulatory and specialty provider clients; number of eligible practices unknown.",
    milestone:"Confirm one non-overlapping workflow and integration sponsor before proposing any pilot.",
    risk:"High product overlap: evaire and AdvantumOne are existing platforms; integration may already be planned. Hold cold outreach pending product/channel review.",
    ask:"Is there a denials or exception workflow that remains manual after integration, and would a limited evaluation be useful?",
    fit:"RCM workflow adjacency; conditional", access:"Named acquisition executive; introduction unknown", conflict:"High — competing automation and existing product roadmap", confidence:"Company announcement via press distribution; buying intent unknown"
  },
  "Varsity Healthcare Partners": {
    person:"JT Thompson",role:"Operating Partner; former CFO of multi-site provider networks",
    source:"https://varsityhealthcarepartners.com/team/john-jt-thompson/",
    route:"Ask investor channel lead whether any shared portfolio CFO can introduce VHP's operating team; otherwise use public firm route.",
    routeUrl:"https://varsityhealthcarepartners.com/operating-partners/",
    value:"Potentially standardized revenue-cycle evaluation across provider platforms, with less diligence burden.",
    candid:"Repeatable conversations with portfolio finance leaders, if authorized by each company.",
    reach:"Multi-site healthcare portfolio; verify active holdings, payer mix and number of medical groups before estimating.",
    milestone:"Secure an operating-partner discovery meeting and one mutually agreed portfolio introduction.",
    risk:"Portfolio CFOs control purchasing; current vendor agreements and competitive relationships unknown.",
    ask:"Which portfolio finance leaders are reviewing billing efficiency in 2027, and could we share a short evaluation checklist?",
    fit:"Multi-site provider and financial operations", access:"Named operating partner; warm route unconfirmed", conflict:"Incumbent vendors; check portfolio-level overlap", confidence:"Primary team biography; opportunity untested"
  },
  "Ascertain": {
    person:"Eli Bernstein", role:"Chief Product Officer",
    source:"https://www.ascertain.com/company",
    route:"Ask product/partnerships whether customer or investor overlap exists; approach product leadership only after mapping workflow boundaries.",
    routeUrl:"https://www.ascertain.com/company",
    value:"Connect adjacent prior-authorization and billing workflows where this reduces manual handoffs for shared customers.",
    candid:"Potential joint workflow and referral path; learn whether prior authorization data could support downstream billing.",
    reach:"Shared customer count and eligible practices unknown; validate through customer discovery.",
    milestone:"One workflow mapping session; agree a narrow shared use case and identify a consenting design partner.",
    risk:"Product roadmaps may overlap; technical feasibility, data permissions and customer demand need validation.",
    ask:"Would a joint workflow map from authorization to claim submission reveal a useful integration opportunity?",
    fit:"Adjacent payer-facing workflows", access:"Named product leader; introduction unknown", conflict:"Moderate — validate product boundaries", confidence:"Primary leadership page; no evidence of partnership intent"
  },
  "Enhanced Healthcare Partners": {
    person:"Samarth Chandra",role:"General Partner; quoted in Optima Medical investment announcement",
    source:"https://www.enhancedhealthcare.com/samarth-chandra",
    route:"Check investor channel ownership and existing relationships with EHP or Optima; request an operator introduction only if appropriate.",
    routeUrl:"https://www.enhancedhealthcare.com/news/2026/12/16/enhanced-healthcare-partners-announces-investment-in-optima-medical-to-accelerate-growth-and-advance-value-based-primary-care",
    value:"A structured assessment of administrative bottlenecks as Optima expands, without conflating value-based payments and fee-for-service billing.",
    candid:"A specific provider platform to assess through the investor channel.",
    reach:"Optima: 35+ clinics and 150+ providers per announcement; eligible billing volume and platform fit unknown.",
    milestone:"Validate billing mix and current systems with an Optima operator; agree whether discovery is worthwhile.",
    risk:"Value-based contracts and current RCM stack may reduce fit; don't assume all visits are fee-for-service.",
    ask:"As Optima expands, would an introduction to the finance/RCM owner be useful to evaluate their billing workflows?",
    fit:"Specific provider platform with expansion plans", access:"Named investment sponsor; warm route unconfirmed", conflict:"Existing vendor and reimbursement mix", confidence:"Primary biography and transaction announcement; interest unverified"
  }
};
const TARGETS = {
  ehr:[8,3,1], rcm:[10,4,2], pe:[12,4,2], adv:[8,3,1]
}; // illustrative monthly reviewed accounts, discovery meetings, qualified opportunities; not forecasts
