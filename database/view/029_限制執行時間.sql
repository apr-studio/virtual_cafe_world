--等待資料庫鎖定多久後取消
-- 0 : 不限制等待鎖定的時間
SHOW lock_timeout;
--SQL執行超過多久後取消
-- 0 : 不限制 SQL 執行時間
SHOW statement_timeout;

SET lock_timeout = '5s';

SET statement_timeout = '30s';