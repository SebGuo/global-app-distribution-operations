-- Reconcile each registration against its event history independently of
-- channel totals. Empty output means all of the following checks pass.
WITH paid_ledger AS (
    SELECT id, MIN(day) AS first_fill
    FROM events
    WHERE kind = 'trade'
    GROUP BY id
), checks AS (
    SELECT 'missing or duplicated cohort' AS reason, a.id
    FROM accounts a LEFT JOIN cohorts c ON c.id = a.id
    GROUP BY a.id HAVING COUNT(c.id) <> 1
    UNION ALL
    SELECT 'invalid route or device', id
    FROM cohorts
    WHERE route IS NULL OR device IS NULL
       OR route NOT IN ('App', 'Website', 'Other')
       OR (route = 'App' AND device NOT IN ('iOS', 'Android'))
       OR (route <> 'App' AND device <> 'N/A')
    UNION ALL
    SELECT 'out of order or incomplete journey', id
    FROM cohorts
    WHERE verified < signup
       OR (funded IS NOT NULL AND (verified IS NULL OR funded < verified))
       OR (paid IS NOT NULL AND (funded IS NULL OR paid < funded))
    UNION ALL
    SELECT 'first paid date differs from ledger', c.id
    FROM cohorts c LEFT JOIN paid_ledger p ON c.id = p.id
    WHERE c.paid IS NOT p.first_fill
    UNION ALL
    SELECT 'event without registration', e.id
    FROM events e LEFT JOIN accounts a ON e.id = a.id
    WHERE a.id IS NULL
)
SELECT reason, COUNT(DISTINCT id) AS affected_accounts
FROM checks GROUP BY reason ORDER BY reason;
