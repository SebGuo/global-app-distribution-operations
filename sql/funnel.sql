-- Collapse repeat fills before joining to a unique registration.
CREATE TABLE cohorts AS
WITH k AS (
 SELECT a.*, min(e.day) verified FROM accounts a LEFT JOIN events e
 ON a.id=e.id AND e.kind='kyc' AND e.day>=a.signup GROUP BY a.id
), d AS (
 SELECT k.*, min(e.day) funded FROM k LEFT JOIN events e
 ON k.id=e.id AND e.kind='deposit' AND e.day>=k.verified GROUP BY k.id
)
SELECT d.*, min(e.day) paid FROM d LEFT JOIN events e
 ON d.id=e.id AND e.kind='trade' AND e.day>=d.funded GROUP BY d.id;

CREATE VIEW breakdown AS
SELECT signup, channel, route, device, count(*) signups,
 count(verified) kyc, count(funded) deposits, count(paid) traders,
 sum(ok) eligible, count(paid) FILTER(WHERE ok) eligible_traders
FROM cohorts GROUP BY signup,channel,route,device;
