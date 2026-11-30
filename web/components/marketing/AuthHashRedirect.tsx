"use client";
import { useEffect } from "react";

/** Email confirmation and password reset links may land on the home page; send them on to the app. */
export default function AuthHashRedirect() {
  useEffect(() => {
    const { hash, search } = window.location;
    if (/access_token=|type=recovery|error_description=/.test(hash) || /[?&]code=/.test(search)) {
      window.location.replace(`/app${search}${hash}`);
    }
  }, []);
  return null;
}
