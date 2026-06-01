-- =====================================================
-- VERIFICATION DE LA BASE DE DONNEES
-- Base: migration_dirtycafe | Table: ventes_cafe
-- =====================================================

-- 1. Combien de lignes ? (doit être 10000)
SELECT COUNT(*) AS total_lignes FROM ventes_cafe;

-- 2. Voir les 10 premieres lignes
SELECT * FROM ventes_cafe LIMIT 10;

-- 3. Voir les 5 dernieres lignes
SELECT * FROM ventes_cafe ORDER BY "Transaction_Date" DESC LIMIT 5;

-- 4. Quels produits ? (pas d'erreurs)
SELECT DISTINCT "Item" FROM ventes_cafe ORDER BY "Item";

-- 5. Dates : plus ancienne et plus récente
SELECT 
    MIN("Transaction_Date") AS date_min,
    MAX("Transaction_Date") AS date_max 
FROM ventes_cafe;

-- 6. Verifier pas de valeurs negatives
SELECT COUNT(*) AS valeurs_negatives 
FROM ventes_cafe 
WHERE "Quantity" < 0 OR "Price_Per_Unit" < 0;

-- 7. Verifier pas de valeurs 'ERROR' residuels
SELECT COUNT(*) AS erreurs_residuelles 
FROM ventes_cafe 
WHERE "Item" = 'ERROR' OR "Payment_Method" = 'ERROR' OR "Location" = 'ERROR';

-- 8. Verification rapide (tout en un)
SELECT 
    COUNT(*) AS total_lignes,
    COUNT(DISTINCT "Transaction_ID") AS ids_uniques,
    SUM(CASE WHEN "Transaction_ID" IS NULL THEN 1 ELSE 0 END) AS ids_nuls,
    MIN("Transaction_Date") AS date_min,
    MAX("Transaction_Date") AS date_max
FROM ventes_cafe;