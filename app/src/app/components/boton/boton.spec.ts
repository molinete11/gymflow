import { Component } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import { Boton } from './boton';

@Component({
  imports: [Boton],
  template: '<app-boton>Reservar</app-boton>',
})
class Host {}

describe('Boton', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Boton],
    }).compileComponents();
  });

  function crea() {
    const fixture = TestBed.createComponent(Boton);
    fixture.detectChanges();
    return fixture;
  }

  it('debe crear el componente', () => {
    expect(crea().componentInstance).toBeTruthy();
  });

  it('proyecta el contenido entre las etiquetas', () => {
    const fixture = TestBed.createComponent(Host);
    fixture.detectChanges();
    expect(fixture.nativeElement.querySelector('button')?.textContent).toContain('Reservar');
  });

  it('aplica la variante primary por defecto', () => {
    const button = crea().nativeElement.querySelector('button') as HTMLButtonElement;
    expect(button.className).toContain('bg-primary');
    expect(button.className).toContain('text-on-primary');
  });

  it('aplica la variante secondary', () => {
    const fixture = crea();
    fixture.componentRef.setInput('variant', 'secondary');
    fixture.detectChanges();
    const button = fixture.nativeElement.querySelector('button') as HTMLButtonElement;
    expect(button.className).toContain('bg-secondary');
    expect(button.className).toContain('text-on-secondary');
  });

  it('desactiva el botón y no deja pulsarlo', () => {
    const fixture = crea();
    fixture.componentRef.setInput('disabled', true);
    fixture.detectChanges();
    const button = fixture.nativeElement.querySelector('button') as HTMLButtonElement;
    expect(button.disabled).toBe(true);
    expect(button.className).toContain('disabled:opacity-40');
  });
});
