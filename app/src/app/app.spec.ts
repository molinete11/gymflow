import { TestBed } from '@angular/core/testing';
import { App } from './app';

describe('App', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [App],
    }).compileComponents();
  });

  function crea() {
    const fixture = TestBed.createComponent(App);
    fixture.detectChanges();
    return fixture;
  }

  it('should create the app', () => {
    expect(crea().componentInstance).toBeTruthy();
  });

  it('mostra la salutació i la propera classe', () => {
    const compiled = crea().nativeElement as HTMLElement;
    expect(compiled.querySelector('h1')?.textContent).toContain('Hola, Marta');
    expect(compiled.textContent).toContain('Spinning');
    expect(compiled.textContent).toContain('Dimarts 19:00 · Sala 2');
  });

  it('fes servir el component boto tres vegades, amb un estat desactivat', () => {
    const compiled = crea().nativeElement as HTMLElement;
    expect(compiled.querySelectorAll('app-boto').length).toBeGreaterThanOrEqual(3);
    expect(compiled.querySelector('app-boto button[disabled]')).toBeTruthy();
  });

  it('canvia entre mode clar i mode fosc', () => {
    const fixture = crea();
    const compiled = fixture.nativeElement as HTMLElement;
    const toggle = compiled.querySelector('button[aria-label="Activa el mode fosc"]') as HTMLButtonElement;

    toggle.click();
    fixture.detectChanges();

    expect(document.documentElement.classList.contains('dark')).toBe(true);
    expect(compiled.querySelector('button[aria-pressed="true"]')).toBeTruthy();
  });
});
