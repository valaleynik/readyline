// @vitest-environment jsdom
import { beforeEach, describe, expect, it } from "vitest";
import { captureSource, getRef, getSource, sourceLabel } from "../web/components/marketing/attribution";

const at = (href: string) => new URL(href) as unknown as Location;

describe("first-touch attribution", () => {
  beforeEach(() => localStorage.clear());
  it("keeps the first source and replaces it only with a new tagged visit", () => {
    captureSource(at("https://www.readylineprep.com/quiz"), "https://www.reddit.com/r/Insurance");
    expect(sourceLabel()).toBe("www.reddit.com");
    captureSource(at("https://www.readylineprep.com/"), "https://www.google.com/");
    expect(sourceLabel()).toBe("www.reddit.com");
    captureSource(at("https://www.readylineprep.com/quiz?utm_source=facebook&utm_medium=paid&utm_campaign=launch"), "");
    expect(sourceLabel()).toBe("facebook / paid");
    expect(getSource().utm_campaign).toBe("launch");
  });
  it("stores only well-formed referral codes", () => {
    captureSource(at("https://www.readylineprep.com/?ref=nothex!!"), "");
    expect(getRef()).toBeNull();
    captureSource(at("https://www.readylineprep.com/?ref=1a2b3c4d"), "");
    expect(getRef()).toBe("1a2b3c4d");
  });
  it("labels a direct visit", () => {
    captureSource(at("https://www.readylineprep.com/"), "");
    expect(sourceLabel()).toBe("direct");
  });
});
