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

  it('debe crear la aplicación', () => {
    expect(crea().componentInstance).toBeTruthy();
  });

  it('muestra el saludo y la próxima clase', () => {
    const compiled = crea().nativeElement as HTMLElement;
    expect(compiled.querySelector('h1')?.textContent).toContain('Hola, Marta');
    expect(compiled.textContent).toContain('Spinning');
    expect(compiled.textContent).toContain('Martes 19:00 · Sala 2');
  });

  it('usa el componente botón tres veces, con un estado desactivado', () => {
    const compiled = crea().nativeElement as HTMLElement;
    expect(compiled.querySelectorAll('app-boton').length).toBeGreaterThanOrEqual(3);
    expect(compiled.querySelector('app-boton button[disabled]')).toBeTruthy();
  });

  it('cambia entre modo claro y modo oscuro', () => {
    const fixture = crea();
    const compiled = fixture.nativeElement as HTMLElement;
    const toggle = compiled.querySelector('button[aria-label="Activar el modo oscuro"]') as HTMLButtonElement;

    toggle.click();
    fixture.detectChanges();

    expect(document.documentElement.classList.contains('dark')).toBe(true);
    expect(compiled.querySelector('button[aria-pressed="true"]')).toBeTruthy();
  });
});
