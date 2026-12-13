// Old test addresses -> current ones, so links shared earlier and students' saved
// history keep working after tests were renamed to "<subject> – Test <n>".
window.TEST_ALIASES = {
  "tnpsc-ae-eec-01": "tnpsc-ae-circuits-01",
  "tnpsc-ae-emf-02": "tnpsc-ae-em-fields-01",
  "tnpsc-ae-emi-03": "tnpsc-ae-measurements-01",
  "tnpsc-ae-csy-04": "tnpsc-ae-control-systems-01",
  "tnpsc-ae-emc-05": "tnpsc-ae-machines-01",
  "tnpsc-ae-psy-06": "tnpsc-ae-power-systems-01",
  "tnpsc-ae-ade-07": "tnpsc-ae-electronics-01",
  "tnpsc-ae-ped-08": "tnpsc-ae-power-electronics-01",
  "tnpsc-ae-dpc-09": "tnpsc-ae-processors-01",
  "tnpsc-ae-res-10": "tnpsc-ae-renewable-energy-01",
  "tnpsc-ae-mock-01": "tnpsc-ae-mixed-practice-01"
};
// Tests whose questions were rebuilt: attempts taken before "since" (ms) are shown
// with the archived question set, so old results and solutions still match.
window.TEST_REVISIONS = {
  "tnpsc-ae-circuits-01": [{ since: 1797139506979, archive: "tnpsc-ae-circuits-01-r1" }],
  "tnpsc-ae-full-mock-01": [{ since: 1797141455770, archive: "tnpsc-ae-full-mock-01-r1" }],
  "tnpsc-ae-full-mock-02": [{ since: 1797141455770, archive: "tnpsc-ae-full-mock-02-r1" }]
};
window.archiveFor = function (id, at) {
  const r = (window.TEST_REVISIONS || {})[id] || [];
  for (const v of r) if (at < v.since) return v;
  return null;
};
window.resolveTestId = function (id) { return (window.TEST_ALIASES || {})[id] || id; };
