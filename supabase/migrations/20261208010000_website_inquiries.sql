create schema if not exists revixly_intake;
revoke all on schema revixly_intake from public;

create table public.website_inquiries (
  id uuid primary key,
  created_at timestamptz not null default now(),
  email text not null,
  message text not null,
  landing_page text not null,
  campaign text not null default ''
);
alter table public.website_inquiries enable row level security;
revoke all on public.website_inquiries from public, anon, authenticated;
create index website_inquiries_email_time on public.website_inquiries (email, created_at desc);
create index website_inquiries_time on public.website_inquiries (created_at desc);

create function revixly_intake.record_inquiry(
  submission_id uuid, reply_email text, note text, page_path text, campaign_name text
) returns void
language plpgsql security definer set search_path = ''
as $$
declare
  normalized_email text := lower(trim(reply_email));
begin
  if submission_id is null or normalized_email is null or length(normalized_email) > 254
     or normalized_email !~ '^[^[:space:]@]+@[^[:space:]@]+[.][^[:space:]@]+$'
     or note is null or length(trim(note)) not between 1 and 1200
     or page_path is null or length(page_path) > 160 or page_path !~ '^/[a-zA-Z0-9/_-]*$'
     or campaign_name is null or length(campaign_name) > 100 then
    raise exception 'Please check the form fields.' using errcode = '22023';
  end if;
  -- Keep retries idempotent, and cap bursts without recording visitor IP addresses.
  perform pg_catalog.pg_advisory_xact_lock(18652719);
  if exists (select 1 from public.website_inquiries where id = submission_id) then
    return;
  end if;
  if (select count(*) from public.website_inquiries
      where email = normalized_email and created_at > now() - interval '1 hour') >= 4
     or (select count(*) from public.website_inquiries
         where created_at > now() - interval '10 minutes') >= 100 then
    raise exception 'Please try again later.' using errcode = 'P0001';
  end if;
  insert into public.website_inquiries(id, email, message, landing_page, campaign)
  values (submission_id, normalized_email, trim(note), page_path, campaign_name);
end;
$$;
revoke all on function revixly_intake.record_inquiry(uuid, text, text, text, text) from public;
grant usage on schema revixly_intake to anon;
grant execute on function revixly_intake.record_inquiry(uuid, text, text, text, text) to anon;

create function public.submit_website_inquiry(
  submission_id uuid, reply_email text, note text, page_path text, campaign_name text
) returns void
language sql security invoker set search_path = ''
as $$
  select revixly_intake.record_inquiry(submission_id, reply_email, note, page_path, campaign_name);
$$;
revoke all on function public.submit_website_inquiry(uuid, text, text, text, text) from public, authenticated;
grant execute on function public.submit_website_inquiry(uuid, text, text, text, text) to anon;
notify pgrst, 'reload schema';
