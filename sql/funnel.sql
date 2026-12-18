-- Earliest qualifying event at each step, within 24 hours of entry.
WITH visits AS (
  SELECT id, platform, channel, MIN(t) AS v
  FROM events WHERE event = 'visit' GROUP BY id, platform, channel
), clicks AS (
  SELECT a.*, MIN(e.t) AS c FROM visits a
  LEFT JOIN events e ON a.id=e.id AND e.event='click'
    AND e.t BETWEEN a.v AND a.v+86400
  GROUP BY a.id, a.platform, a.channel, a.v
), opens AS (
  SELECT a.*, MIN(e.t) AS o FROM clicks a
  LEFT JOIN events e ON a.id=e.id AND e.event='first_open'
    AND e.t BETWEEN a.c AND a.v+86400
  GROUP BY a.id, a.platform, a.channel, a.v, a.c
)
SELECT platform, channel, COUNT(*) AS visits, COUNT(c) AS clicks,
       COUNT(o) AS first_opens,
       ROUND(100.0*COUNT(c)/COUNT(*),2) AS click_pct,
       ROUND(100.0*COUNT(o)/NULLIF(COUNT(c),0),2) AS open_per_click_pct,
       ROUND(100.0*COUNT(o)/COUNT(*),2) AS open_per_visit_pct
FROM opens GROUP BY platform, channel ORDER BY platform, channel;
