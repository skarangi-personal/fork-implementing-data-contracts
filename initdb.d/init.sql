create user mark with encrypted password 'mark';
create role administrator;
create role marketing;
grant marketing to mark;
grant administrator to postgres;
-- Grant select access to user 'other' on all (including future) tables
-- alter default privileges in schema public grant all on tables to other;