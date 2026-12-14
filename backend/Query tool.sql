GRANT CONNECT ON DATABASE hospiguide TO hospiguide_app;
GRANT USAGE ON SCHEMA public TO hospiguide_app;

GRANT SELECT ON TABLE public.users TO hospiguide_app;
GRANT SELECT, INSERT, DELETE ON TABLE public.sessions TO hospiguide_app;
GRANT SELECT, INSERT, UPDATE ON TABLE public.fiches_information TO hospiguide_app;
GRANT SELECT, INSERT ON TABLE public.evenements_chat TO hospiguide_app;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO hospiguide_app;